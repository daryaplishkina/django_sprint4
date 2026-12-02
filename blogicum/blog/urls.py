"""URL-маршруты приложения blog."""

from django.urls import path
from . import views


app_name = 'blog'

urlpatterns = [
    # Главная страница со списком постов
    path('', views.index, name='index'),
    
    # Детальная страница поста
    path('posts/<int:post_id>/', views.post_detail, name='post_detail'),
    
    # Посты по категории
    path('category/<slug:category_slug>/', views.category_posts, name='category_posts'),
    
    # Редактирование профиля (важно: до profile/<username>/)
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    
    # Профиль пользователя
    path('profile/<str:username>/', views.profile, name='profile'),
    
    # CRUD операции для постов
    path('posts/create/', views.create_post, name='create_post'),
    path('posts/<int:post_id>/edit/', views.edit_post, name='edit_post'),
    path('posts/<int:post_id>/delete/', views.delete_post, name='delete_post'),
    
    # CRUD операции для комментариев
    path('posts/<int:post_id>/comment/', views.add_comment, name='add_comment'),
    path('posts/<int:post_id>/edit_comment/<int:comment_id>/', views.edit_comment, name='edit_comment'),
    path('posts/<int:post_id>/delete_comment/<int:comment_id>/', views.delete_comment, name='delete_comment'),
]