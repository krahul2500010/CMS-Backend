from django.db import models
from django.conf import settings
from common.models import TenantModel
from apps.customers.models import Customer, Lead

class Task(TenantModel):
    PRIORITY_CHOICES = [
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
        ('CRITICAL', 'Critical'),
    ]
    STATUS_CHOICES = [
        ('TODO', 'To Do'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    due_date = models.DateTimeField(null=True, blank=True)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='MEDIUM')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='TODO')
    assigned_to = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='assigned_tasks')
    
    # SLA & Escalation
    sla_deadline = models.DateTimeField(null=True, blank=True)
    is_escalated = models.BooleanField(default=False)
    escalation_level = models.PositiveIntegerField(default=0)
    
    # Links to Lead or Customer
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, null=True, blank=True, related_name='tasks')
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, null=True, blank=True, related_name='tasks')

    ai_metadata = models.JSONField(default=dict, blank=True, help_text="AI-generated priority weighting and completion estimates")

    def check_sla(self):
        if self.sla_deadline and timezone.now() > self.sla_deadline and self.status != 'COMPLETED':
            return True
        return False

    def __str__(self):
        return f"{self.title} ({self.status})"
