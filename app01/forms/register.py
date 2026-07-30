from django import forms
from django.core.validators import RegexValidator
from app01.models import User


class RegisterForm(forms.Form):
    username = forms.CharField(max_length=10, min_length=1, required=True, label='用户名:',
                               widget=forms.TextInput(attrs={'placeholder': '输入昵称嘛'}),
                               error_messages={'required': '这是必填项宝',
                                               'max_length': '长度太长了亲',
                                               'min_length': '长度太短了亲', })

    password = forms.CharField(max_length=8, min_length=8, required=True, label='密码:',
                               widget=forms.TextInput(attrs={'placeholder': '输入密码嘛'}),
                               error_messages={'required': '这是必填项宝',
                                               'max_length': '长度限制8位亲',
                                               'min_length': '长度限制8位亲', })

    password_again = forms.CharField(max_length=8, min_length=8, required=True, label='再次输入密码:',
                                     widget=forms.TextInput(attrs={'placeholder': '再输一遍嘛'}),
                                     error_messages={'required': '这是必填项宝',
                                                     'max_length': '长度限制8位亲',
                                                     'min_length': '长度限制8位亲', })

    email = forms.EmailField(required=False, label='邮箱:',
                             widget=forms.EmailInput(attrs={'placeholder': '邮箱可以不填亲'}),
                             error_messages={'invalid': '格式错误亲'}, )

    phone = forms.CharField(required=False, max_length=11, min_length=11,  label='电话: ',
                            widget=forms.TextInput(attrs={'placeholder': '电话可以不填亲'}),
                            error_messages={'max_length': '长度是11位的宝',
                                            'min_length': '长度是11位的宝', },
                            validators=[RegexValidator(r'^1[3-9]\d{9}$', '格式错误亲')])

    def clean(self):
        username = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')
        password_again = self.cleaned_data.get('password_again')
        user = User.objects.filter(username=username).exists()
        if user:
            self.add_error('username', '该用户名已存在')
        if password != password_again:
            self.add_error('password_again', '两次密码不一致')
        return self.cleaned_data
