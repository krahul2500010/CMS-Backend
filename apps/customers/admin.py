from django.contrib import admin
from .models import Lead, Customer

@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'status', 'assigned_to')
    list_filter = ('status', 'source')
    search_fields = ('first_name', 'last_name', 'email', 'company')

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'company', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('first_name', 'last_name', 'email', 'company')
