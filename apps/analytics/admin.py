from django.contrib import admin
from .models import RevenueRecord, KPI, Report

@admin.register(RevenueRecord)
class RevenueRecordAdmin(admin.ModelAdmin):
    list_display = ('deal', 'amount', 'recorded_at', 'organization')

@admin.register(KPI)
class KPIAdmin(admin.ModelAdmin):
    list_display = ('name', 'value', 'measured_at', 'organization')

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('title', 'generated_at', 'organization')
