from django.db import models
from common.models import TenantModel
from apps.customers.models import Customer
from apps.deals.models import Deal

class RevenueRecord(TenantModel):
    deal = models.ForeignKey(Deal, on_delete=models.CASCADE, related_name='revenue_records')
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    recorded_at = models.DateTimeField(auto_now_add=True)
    description = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.amount} - {self.deal.title}"

class KPI(TenantModel):
    name = models.CharField(max_length=100)
    value = models.DecimalField(max_digits=15, decimal_places=4)
    measured_at = models.DateTimeField(auto_now_add=True)
    metadata = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return f"{self.name}: {self.value}"

class Report(TenantModel):
    title = models.CharField(max_length=200)
    data = models.JSONField()
    generated_at = models.DateTimeField(auto_now_add=True)
