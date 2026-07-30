from django.shortcuts import render, HttpResponse, redirect
from django.http import JsonResponse
from django.views import View
from django.db.models import F
from app01.models import User, Music, Tag, Category, Comment, LikeOrDislike
from django.contrib import auth
from django.contrib.auth.mixins import LoginRequiredMixin


# Create your views here.
class HomePageView(View):
    def get(self, request, *args, **kwargs):
        author_id = request.GET.get('author', None)

        if author_id:
            author = User.objects.get(id=author_id)
            list_music = Music.objects.filter(user=author).all()
            author = author.username
        else:
            list_music = Music.objects.all()
            author = '本网站'
        return render(request, 'app02/list_music.html', locals())


class LikeOrDislikeView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        back_dict = {'code': 0, 'message': ''}
        user_id = request.GET.get('user_id')
        music_id = request.GET.get('music_id')
        kind = request.GET.get('kind')
        is_like = True if kind == 'up' else False

        obj = LikeOrDislike.objects.filter(user_id=user_id, music_id=music_id, is_like=is_like)
        music_obj = Music.objects.filter(id=music_id).first()
        if obj:
            obj.delete()
            back_dict['code'] = 200
            back_dict['message'] = -1
            if kind == 'up':
                number = music_obj.like_num
                music_obj.like_num = 0 if not number else number - 1
            else:
                number = music_obj.dislike_num
                music_obj.dislike_num = 0 if not number else number - 1
        else:
            LikeOrDislike.objects.create(user_id=user_id, music_id=music_id, is_like=is_like)
            back_dict['code'] = 200
            back_dict['message'] = 1
            if kind == 'up':
                music_obj.like_num += 1
            else:
                music_obj.dislike_num += 1
        music_obj.save()
        return JsonResponse(back_dict)


class CommentsView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        back_dict = {'code': 0, 'message': ''}
        music_id = request.GET.get('music_id')
        comments_set = Comment.objects.filter(music_id=music_id).all()
        if comments_set:
            back_dict['code'] = 200
            back_dict['message'] = []
            for comment in comments_set:
                back_dict['message'].append([comment.user.username, comment.comment])
        else:
            back_dict['code'] = 201
            back_dict['message'] = '暂时没有评论哦'
        return JsonResponse(back_dict)

    def post(self, request, *args, **kwargs):
        user_id = request.GET.get('user_id')
        music_id = request.GET.get('music_id')
        content = request.POST.get('content')

        Comment.objects.create(comment=content, user_id=user_id, music_id=music_id)
        Music.objects.filter(id=music_id).update(comment_num=F('comment_num')+1)
        return redirect('/')
