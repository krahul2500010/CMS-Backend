from django.db import models
from django.conf import settings
from common.models import TenantModel

class Lead(TenantModel):
    STATUS_CHOICES = [
        ('NEW', 'New'),
        ('CONTACTED', 'Contacted'),
        ('QUALIFIED', 'Qualified'),
        ('LOST', 'Lost'),
        ('CONVERTED', 'Converted'),
    ]
    
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True)
    company = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='NEW')
    source = models.CharField(max_length=100, blank=True)
    assigned_to = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='assigned_leads')
    notes = models.TextField(blank=True)
    ai_metadata = models.JSONField(default=dict, blank=True, help_text="AI-generated insights, scoring, and predictions")

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.company})"

class Customer(TenantModel):
    lead = models.OneToOneField(Lead, on_delete=models.SET_NULL, null=True, blank=True, related_name='converted_customer')
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True)
    company = models.CharField(max_length=100, blank=True)
    assigned_to = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='assigned_customers')
    is_active = models.BooleanField(default=True)
    ai_metadata = models.JSONField(default=dict, blank=True, help_text="AI-generated insights, scoring, and predictions")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
