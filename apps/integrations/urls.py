from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ExternalServiceConfigViewSet, WebhookViewSet, IntegrationLogViewSet

router = DefaultRouter()
router.register(r'configs', ExternalServiceConfigViewSet)
router.register(r'webhooks', WebhookViewSet)
router.register(r'logs', IntegrationLogViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
