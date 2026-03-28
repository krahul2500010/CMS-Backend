from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import NotificationTemplateViewSet, NotificationViewSet

router = DefaultRouter()
router.register(r'templates', NotificationTemplateViewSet)
router.register(r'messages', NotificationViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
