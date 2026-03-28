from django.contrib import admin
from .models import AuditLog

@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('action', 'module', 'user', 'organization', 'created_at')
    list_filter = ('action', 'organization')
    search_fields = ('module', 'entity_id')
