from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect, HttpResponse
from django.http import JsonResponse
from django.views import View
from app01.forms.register import RegisterForm
from app01.models import User, Music, Tag, Category, Comment, LikeOrDislike
from django.db.models import F
from django.contrib import auth
import json

# Create your views here.
class RegisterView(View):
    def get(self, request, *args, **kwargs):
        register_form = RegisterForm()
        return render(request, 'app01/register.html', locals())

    def post(self, request, *args, **kwargs):
        back_dict = {'code': 0, 'message': ''}
        register_form = RegisterForm(data=request.POST)

        if register_form.is_valid():
            back_dict['code'] = 2000
            back_dict['message'] = '/app01/login/'

            file = request.FILES.get('avatar')
            if file:
                register_form.cleaned_data['avatar'] = file
            register_form.cleaned_data.pop('password_again')
            User.objects.create_user(**register_form.cleaned_data)

        else:
            back_dict['code'] = 2001
            back_dict['message'] = register_form.errors

        return JsonResponse(back_dict)


class LoginView(View):
    def get(self, request, *args, **kwargs):
        return render(request, 'app01/login.html')

    def post(self, request, *args, **kwargs):
        back_dict = {'code': 0, 'message': ''}

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = auth.authenticate(username=username, password=password)
        if user:
            auth.login(request, user)
            back_dict['code'] = 2000
            next_url = request.GET.get('next')
            if next_url:
                back_dict['message'] = next_url
            else:
                back_dict['message'] = '/'
        else:
            back_dict['code'] = 2001
            back_dict['message'] = '用户名或密码错误'
        return JsonResponse(back_dict)


class AdminView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        return render(request, 'app01/admin.html')


class AdminUserChangeView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        return render(request, 'app01/admin_user_change.html', locals())

    def post(self, request, *args, **kwargs):
        back_dict = {'code': 0, 'message': ""}

        user_id = request.POST.get('user_id')
        username = request.POST.get('username')
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        again_password = request.POST.get('again_password')
        user = User.objects.filter(id=user_id).first()

        if not username or not old_password or not new_password or not again_password:
            back_dict['code'] = 201
            back_dict['message'] = '请写全信息'
        else:
            if not user:
                back_dict['code'] = 201
                back_dict['message'] = '用户不存在'
            else:
                if not request.user.check_password(old_password):
                    back_dict['code'] = 201
                    back_dict['message'] = '旧密码错误'
                else:
                    if new_password != again_password:
                        back_dict['code'] = 201
                        back_dict['message'] = '两次密码不一致'
                    else:
                        back_dict['code'] = 200
                        back_dict['message'] = '/app01/admin_user/'
                        file = request.FILES.get('avatar')
                        if file:
                            user.avatar = file
                        user.username = username
                        request.user.set_password(new_password)
                        user.save()
        return JsonResponse(back_dict)


class AdminMusicEditView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        return render(request, 'app01/admin_music.html')

    def post(self, request, *args, **kwargs):
        kind = kwargs.get('kind')
        if kind == 'add':
            add_music = dict()

            add_music['user'] = request.user
            add_music['music_name'] = request.POST.get('name')
            add_music['music'] = request.FILES.get('content_file')
            picture_file = request.FILES.get('picture_file')
            category = request.POST.get('category')
            tags = request.POST.get('tag')

            if picture_file:
                add_music['music_picture'] = picture_file
            if category:
                add_music['category'] = Category.objects.filter(id=category).first()

            new_music = Music.objects.create(**add_music)
            if tags:
                tags = [int(i) for i in tags.split(',')]
                new_music.tags.set(tags)
                new_music.save()
        else:
            music_obj = Music.objects.filter(id=json.loads(request.body))
            if music_obj:
                music_obj.delete()

        return JsonResponse({'code': 200, 'message': '/app01/admin_music/'})


class AdminTagEditView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        return render(request, 'app01/admin_tag.html', locals())

    def post(self, request, *args, **kwargs):
        kind = kwargs.get('kind', None)
        user_id = request.user.id
        if kind and kind == 'add':
            tag_add = request.GET.get('content')
            Tag.objects.create(user_id=user_id, tag_name=tag_add)
        else:
            tag_delete = request.GET.get('content')
            tag_delete = Tag.objects.filter(id=tag_delete)
            tag_delete.delete()
        return JsonResponse({'code': 200, 'message': '/app01/admin_tag/'})


class AdminCategoryEditView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        return render(request, 'app01/admin_category.html', locals())

    def post(self, request, *args, **kwargs):
        kind = kwargs.get('kind', None)
        user_id = request.user.id
        if kind and kind == 'add':
            category_add = request.GET.get('content')
            Category.objects.create(user_id=user_id, category_name=category_add)
        else:
            category_delete = request.GET.get('content')
            category_delete = Category.objects.filter(id=category_delete)
            category_delete.delete()
        return JsonResponse({'code': 200, 'message': '/app01/admin_category/'})


class AdminCommentDeleteView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        return render(request, 'app01/admin_comment.html', locals())

    def post(self, request, *args, **kwargs):
        comment_id = request.GET.get('comment_id')
        delete_comment = Comment.objects.filter(id=comment_id)
        music_obj = delete_comment.first().music
        music_obj.comment_num -= 1
        music_obj.save()
        delete_comment.delete()
        return JsonResponse({'code': 200, 'message': '/app01/admin_comment/'})


class LogOutView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        auth.logout(request)
        print('用户', request.user.username, '退出登录')
        return redirect('/')
