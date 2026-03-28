from django.contrib import admin
from .models import WorkflowTemplate, WorkflowState, WorkflowTransition, WorkflowInstance

@admin.register(WorkflowTemplate)
class WorkflowTemplateAdmin(admin.ModelAdmin):
    list_display = ('name', 'entity_type', 'is_active', 'organization')

@admin.register(WorkflowState)
class WorkflowStateAdmin(admin.ModelAdmin):
    list_display = ('name', 'template', 'is_initial', 'is_final', 'order')

@admin.register(WorkflowTransition)
class WorkflowTransitionAdmin(admin.ModelAdmin):
    list_display = ('from_state', 'to_state', 'trigger_event', 'template')

@admin.register(WorkflowInstance)
class WorkflowInstanceAdmin(admin.ModelAdmin):
    list_display = ('template', 'entity_id', 'current_state', 'organization')
