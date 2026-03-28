from django.db.models import Sum, Count, Avg
from .models import RevenueRecord, KPI
from apps.deals.models import Deal
from apps.customers.models import Lead, Customer

class AnalyticsService:
    @staticmethod
    def calculate_revenue_kpis(org):
        total_revenue = RevenueRecord.objects.filter(organization=org).aggregate(Sum('amount'))['amount__sum'] or 0
        avg_deal_size = Deal.objects.filter(organization=org).aggregate(Avg('amount'))['amount__avg'] or 0
        
        KPI.objects.create(
            organization=org,
            name="TOTAL_REVENUE",
            value=total_revenue
        )
        return total_revenue

    @staticmethod
    def calculate_conversion_rate(org):
        total_leads = Lead.objects.filter(organization=org).count()
        if total_leads == 0:
            return 0
            
        converted_leads = Lead.objects.filter(organization=org, status='CONVERTED').count()
        rate = (converted_leads / total_leads) * 100
        
        KPI.objects.create(
            organization=org,
            name="LEAD_CONVERSION_RATE",
            value=rate
        )
        return rate
