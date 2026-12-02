"""Настройки админ-зоны для приложения blog."""

from django.contrib import admin

from blog.models import Category, Comment, Location, Post


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Администратор комментариев: список, фильтры, поиск, сортировка."""
    
    list_display = ('id', 'author', 'post', 'short_text', 'created_at')
    list_filter = ('created_at', 'author')
    search_fields = ('text', 'author__username', 'post__title')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)

    @admin.display(description='Текст')
    def short_text(self, obj):
        """Сокращает текст комментария до 50 символов."""
        return obj.text[:50]


# Регистрация моделей с настройками по умолчанию
admin.site.register(Category)
admin.site.register(Location)
admin.site.register(Post)