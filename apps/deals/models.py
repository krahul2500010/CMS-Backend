from django.db import models
from django.conf import settings
from common.models import TenantModel
from apps.customers.models import Customer

class Deal(TenantModel):
    STAGE_CHOICES = [
        ('DISCOVERY', 'Discovery'),
        ('PROPOSAL', 'Proposal'),
        ('NEGOTIATION', 'Negotiation'),
        ('CLOSED_WON', 'Closed Won'),
        ('CLOSED_LOST', 'Closed Lost'),
    ]
    
    title = models.CharField(max_length=200)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='deals')
    amount = models.DecimalField(max_digits=15, decimal_places=2, default=0.00)
    stage = models.CharField(max_length=20, choices=STAGE_CHOICES, default='DISCOVERY')
    expected_close_date = models.DateField(null=True, blank=True)
    assigned_to = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='assigned_deals')
    description = models.TextField(blank=True)
    ai_metadata = models.JSONField(default=dict, blank=True, help_text="AI-generated revenue predictions and health scores")

    def __str__(self):
        return f"{self.title} - {self.customer.company}"
