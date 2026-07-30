from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.
class Father(models.Model):
    is_deleted = models.BooleanField(default=False)

    class Meta:
        abstract = True



class User(AbstractUser, Father):
    username = models.CharField(max_length=10, unique=True, verbose_name="用户名")
    avatar = models.ImageField(upload_to="avatars/", default="avatars/default_avatar.png", verbose_name="头像")
    email = models.EmailField(null=True, blank=True, verbose_name="邮箱名")
    phone = models.CharField(max_length=11, null=True, blank=True, verbose_name="电话")

    class Meta:
        verbose_name = "用户们"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.username


class Music(Father):
    music_name = models.CharField(max_length=30, verbose_name="歌曲名")
    music = models.FileField(upload_to="music/", verbose_name="歌曲")
    music_picture = models.ImageField(upload_to="music_picture/", default="music_picture/elsa.png", verbose_name='歌曲图')
    created_time = models.DateTimeField(auto_now_add=True)

    like_num = models.IntegerField(default=0, verbose_name="点赞数")
    dislike_num = models.IntegerField(default=0, verbose_name="点踩数")
    comment_num = models.IntegerField(default=0, verbose_name="评论数")

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="music", verbose_name="发布者")
    category = models.ForeignKey('Category', related_name='music',
                                 on_delete=models.SET_NULL, null=True, blank=True, verbose_name="分类")
    tags = models.ManyToManyField('Tag', related_name='music', verbose_name="标签", blank=True)

    class Meta:
        verbose_name = "曲库"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.music_name


class Category(Father):
    category_name = models.CharField(max_length=20, verbose_name="分类名")

    user = models.ForeignKey('User', on_delete=models.CASCADE, related_name="category", verbose_name="用户")

    class Meta:
        verbose_name = "分类"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.category_name


class Tag(Father):
    tag_name = models.CharField(max_length=20, verbose_name="标签名")

    user = models.ForeignKey('User', on_delete=models.CASCADE, related_name="tag", verbose_name="用户")

    class Meta:
        verbose_name = '标签'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.tag_name


class LikeOrDislike(models.Model):
    is_like = models.BooleanField(default=False)

    user = models.ForeignKey('User', on_delete=models.CASCADE, related_name="likeOrDislike", verbose_name="用户")
    music = models.ForeignKey('Music', on_delete=models.CASCADE, related_name="likeOrDislike", verbose_name="歌曲")

    class Meta:
        verbose_name = '点赞点踩'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.user.username


class Comment(models.Model):
    comment = models.TextField(verbose_name="评论")

    user = models.ForeignKey('User', on_delete=models.CASCADE, related_name="comment", verbose_name="用户")
    music = models.ForeignKey('Music', on_delete=models.CASCADE, related_name="comment", verbose_name="歌曲")

    class Meta:
        verbose_name = '评论'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.comment
