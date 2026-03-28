from django.db import models
from common.models import TenantModel

class WorkflowTemplate(TenantModel):
    name = models.CharField(max_length=100)
    entity_type = models.CharField(max_length=50, help_text="e.g., Lead, Deal, Task")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.entity_type})"

class WorkflowState(TenantModel):
    template = models.ForeignKey(WorkflowTemplate, on_delete=models.CASCADE, related_name='states')
    name = models.CharField(max_length=100)
    is_initial = models.BooleanField(default=False)
    is_final = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.name} [{self.template.name}]"

class WorkflowTransition(TenantModel):
    template = models.ForeignKey(WorkflowTemplate, on_delete=models.CASCADE, related_name='transitions')
    from_state = models.ForeignKey(WorkflowState, on_delete=models.CASCADE, related_name='outgoing_transitions')
    to_state = models.ForeignKey(WorkflowState, on_delete=models.CASCADE, related_name='incoming_transitions')
    trigger_event = models.CharField(max_length=100)
    condition_logic = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return f"{self.from_state.name} -> {self.to_state.name} via {self.trigger_event}"

class WorkflowInstance(TenantModel):
    template = models.ForeignKey(WorkflowTemplate, on_delete=models.CASCADE)
    entity_id = models.UUIDField()
    current_state = models.ForeignKey(WorkflowState, on_delete=models.SET_NULL, null=True)
    history = models.JSONField(default=list)
