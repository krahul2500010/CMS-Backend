from django.db import models
from django.conf import settings
from common.models import TenantModel

class NotificationTemplate(TenantModel):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=255)
    body_html = models.TextField()
    body_text = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Notification(TenantModel):
    CHANNEL_CHOICES = [
        ('EMAIL', 'Email'),
        ('IN_APP', 'In-App'),
        ('SMS', 'SMS'),
    ]
    
    recipient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    channel = models.CharField(max_length=20, choices=CHANNEL_CHOICES)
    subject = models.CharField(max_length=255)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    sent_at = models.DateTimeField(auto_now_add=True)
    metadata = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return f"{self.channel} to {self.recipient.email}: {self.subject}"
