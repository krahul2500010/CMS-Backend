from django.db import models
from django.conf import settings
from common.models import BaseModel # Audit logs are global but linked to Org if applicable

class AuditLog(BaseModel):
    organization = models.ForeignKey('users.Organization', on_delete=models.SET_NULL, null=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=50) # CREATE, UPDATE, DELETE, LOGIN, etc.
    module = models.CharField(max_length=100)
    entity_id = models.CharField(max_length=255, blank=True)
    old_values = models.JSONField(default=dict, null=True)
    new_values = models.JSONField(default=dict, null=True)
    ip_address = models.GenericIPAddressField(null=True)
    user_agent = models.TextField(blank=True)

    class Meta:
        ordering = ['-created_at']
