"""Конфигурация URL-маршрутов проекта blogicum."""

from django.contrib import admin
from django.urls import include, path
from blog import views as blog_views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    # Приложение blog (главная страница)
    path('', include('blog.urls')),
    
    # Статические страницы (о проекте и др.)
    path('pages/', include('pages.urls')),
    
    # Административная панель Django
    path('admin/', admin.site.urls),
    
    # Встроенная система аутентификации Django (login, logout, password_change)
    path('auth/', include('django.contrib.auth.urls')),
    
    # Регистрация нового пользователя
    path('auth/registration/', blog_views.registration, name='registration'),
]

# Пользовательские обработчики HTTP-ошибок
handler403 = 'pages.views.csrf_failure'     # Ошибка 403 (CSRF)
handler404 = 'pages.views.page_not_found'   # Ошибка 404 (страница не найдена)
handler500 = 'pages.views.server_error'     # Ошибка 500 (внутренняя ошибка сервера)

# Раздача медиафайлов только в режиме отладки (DEBUG=True)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)