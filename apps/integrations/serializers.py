from rest_framework import serializers
from .models import ExternalServiceConfig, Webhook, IntegrationLog

class ExternalServiceConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExternalServiceConfig
        fields = '__all__'

class WebhookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Webhook
        fields = '__all__'

class IntegrationLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = IntegrationLog
        fields = '__all__'
