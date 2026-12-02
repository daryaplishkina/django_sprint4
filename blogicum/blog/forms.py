"""Формы для создания и редактирования постов и комментариев."""

from django import forms

from .models import Post, Comment


class PostForm(forms.ModelForm):
    """Форма для создания/редактирования поста с настройкой виджета даты."""
    
    class Meta:
        model = Post
        fields = (
            "title",       # Заголовок поста
            "text",        # Текст поста
            "pub_date",    # Дата публикации
            "location",    # Локация
            "category",    # Категория
            "image",       # Изображение
            "is_published",# Статус публикации
        )
        widgets = {
            "pub_date": forms.DateTimeInput(
                attrs={"type": "datetime-local"},  # HTML5 виджет выбора даты и времени
                format="%Y-%m-%dT%H:%M",           # Формат для совместимости с браузером
            ),
        }


class CommentForm(forms.ModelForm):
    """Форма для добавления комментария (только текст)."""
    
    class Meta:
        model = Comment
        fields = ("text",)  # Единственное поле — текст комментария