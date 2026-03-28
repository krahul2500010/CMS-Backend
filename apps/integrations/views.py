from rest_framework import viewsets
from .models import ExternalServiceConfig, Webhook, IntegrationLog
from .serializers import ExternalServiceConfigSerializer, WebhookSerializer, IntegrationLogSerializer

class ExternalServiceConfigViewSet(viewsets.ModelViewSet):
    queryset = ExternalServiceConfig.objects.all()
    serializer_class = ExternalServiceConfigSerializer

class WebhookViewSet(viewsets.ModelViewSet):
    queryset = Webhook.objects.all()
    serializer_class = WebhookSerializer

class IntegrationLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = IntegrationLog.objects.all()
    serializer_class = IntegrationLogSerializer
