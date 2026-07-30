from django.urls import path, re_path
from app02 import views

app_name = 'app02'
urlpatterns = [
    path('LikeOrDislike/', views.LikeOrDislikeView.as_view(), name='LikeOrDislike'),
    path('Comments/', views.CommentsView.as_view(), name='Comments'),
]