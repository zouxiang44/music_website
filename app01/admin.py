from django.contrib import admin
from app01 import models


# Register your models here.
@admin.register(models.User)
class UserAdmin(admin.ModelAdmin):
    pass


@admin.register(models.Music)
class MusicAdmin(admin.ModelAdmin):
    pass


@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    pass


@admin.register(models.Tag)
class TagAdmin(admin.ModelAdmin):
    pass


@admin.register(models.Comment)
class CommentAdmin(admin.ModelAdmin):
    pass


@admin.register(models.LikeOrDislike)
class LikeOrDislikeAdmin(admin.ModelAdmin):
    pass
