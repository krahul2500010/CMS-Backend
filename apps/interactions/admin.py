from django.contrib import admin
from .models import Interaction

@admin.register(Interaction)
class InteractionAdmin(admin.ModelAdmin):
    list_display = ('type', 'subject', 'user', 'lead', 'customer', 'created_at')
    list_filter = ('type',)
    search_fields = ('subject', 'content')
