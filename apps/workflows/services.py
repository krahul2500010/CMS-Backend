from django.utils import timezone
from .models import WorkflowInstance, WorkflowTransition

class WorkflowService:
    @staticmethod
    def initialize_workflow(template, entity_id):
        initial_state = template.states.get(is_initial=True)
        return WorkflowInstance.objects.create(
            organization=template.organization,
            template=template,
            entity_id=entity_id,
            current_state=initial_state,
            history=[{
                "state": initial_state.name,
                "timestamp": timezone.now().isoformat(),
                "event": "INITIALIZED"
            }]
        )

    @staticmethod
    def trigger_event(instance, event_name, context=None):
        transition = WorkflowTransition.objects.filter(
            template=instance.template,
            from_state=instance.current_state,
            trigger_event=event_name
        ).first()

        if not transition:
            raise ValueError(f"No transition found for event '{event_name}' from state '{instance.current_state.name}'")

        # Logic to check transition conditions from transition.condition_logic would go here
        
        old_state = instance.current_state
        instance.current_state = transition.to_state
        instance.history.append({
            "from_state": old_state.name,
            "to_state": transition.to_state.name,
            "event": event_name,
            "timestamp": timezone.now().isoformat(),
            "context": context or {}
        })
        instance.save()
        return instance
