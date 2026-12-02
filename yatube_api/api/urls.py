from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import PostViewSet, GroupViewSet, CommentViewSet

# Создаем роутер
router = DefaultRouter()
# Регистрируем наши вьюсеты
router.register('posts', PostViewSet, basename='posts')
router.register('groups', GroupViewSet, basename='groups')
# Для комментариев используем регулярное выражение, чтобы передать post_id в URL
router.register(r'posts/(?P<post_id>\d+)/comments', CommentViewSet, basename='comments')

urlpatterns = [
    path('', include(router.urls)),
]