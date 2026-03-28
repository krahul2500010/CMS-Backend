from django.contrib import admin
from .models import ExternalServiceConfig, Webhook, IntegrationLog

@admin.register(ExternalServiceConfig)
class ExternalServiceConfigAdmin(admin.ModelAdmin):
    list_display = ('service_name', 'base_url', 'is_active', 'organization')

@admin.register(Webhook)
class WebhookAdmin(admin.ModelAdmin):
    list_display = ('event_type', 'target_url', 'is_active', 'organization')

@admin.register(IntegrationLog)
class IntegrationLogAdmin(admin.ModelAdmin):
    list_display = ('service', 'status_code', 'timestamp', 'organization')
