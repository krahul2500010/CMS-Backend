from django.contrib import admin
from .models import Deal

@admin.register(Deal)
class DealAdmin(admin.ModelAdmin):
    list_display = ('title', 'customer', 'amount', 'stage', 'assigned_to')
    list_filter = ('stage',)
    search_fields = ('title', 'description')
