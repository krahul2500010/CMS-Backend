from django.db import models
from common.models import TenantModel

class ExternalServiceConfig(TenantModel):
    service_name = models.CharField(max_length=100)
    api_key = models.CharField(max_length=255, blank=True)
    base_url = models.URLField()
    is_active = models.BooleanField(default=True)
    settings = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return f"{self.service_name} ({self.organization.name})"

class Webhook(TenantModel):
    target_url = models.URLField()
    event_type = models.CharField(max_length=100, help_text="e.g., deal.created, ticket.resolved")
    secret_token = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.event_type} -> {self.target_url}"

class IntegrationLog(TenantModel):
    service = models.ForeignKey(ExternalServiceConfig, on_delete=models.SET_NULL, null=True)
    request_data = models.JSONField()
    response_data = models.JSONField()
    status_code = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)
