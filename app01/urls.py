from django.urls import path, re_path
from app01 import views

app_name = 'app01'
urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='Register'),
    path('login/', views.LoginView.as_view(), name='Login'),
    path('loginout/', views.LogOutView.as_view(), name='LoginOut'),
    path('admin/', views.AdminView.as_view(), name='Admin'),
    path('admin_user/', views.AdminUserChangeView.as_view(), name='AdminUserChange'),
    path('admin_music/', views.AdminMusicEditView.as_view(), name='AdminMusicEdit'),
    path('admin_music/<str:kind>/', views.AdminMusicEditView.as_view(), name='AdminMusicEdit'),
    path('admin_category/', views.AdminCategoryEditView.as_view(), name='AdminCategoryEdit'),
    path('admin_category/<str:kind>/', views.AdminCategoryEditView.as_view(), name='AdminCategoryAddOrDelete'),
    path('admin_tag/', views.AdminTagEditView.as_view(), name='AdminTagEdit'),
    path('admin_tag/<str:kind>/', views.AdminTagEditView.as_view(), name='AdminTagAddOrDelete'),
    path('admin_comment/', views.AdminCommentDeleteView.as_view(), name='AdminCommentDelete'),
]
