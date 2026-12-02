from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from rest_framework.authtoken import views as auth_views  # <-- импорт для токена

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 1. Эндпоинт для получения токена
    path('api/v1/api-token-auth/', auth_views.obtain_auth_token),
    
    # 2. Подключаем маршруты приложения api
    path('api/v1/', include('api.urls')),
]


# Раздача медиа и статики в режиме разработки (оставляем как было)
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL, document_root=settings.MEDIA_ROOT
    )
    urlpatterns += static(
        settings.STATIC_URL, document_root=settings.STATIC_ROOT
    )