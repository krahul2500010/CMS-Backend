from celery import shared_task
from .models import Workflow, WorkflowAction

@shared_task
def execute_workflow_actions(trigger_name, entity_id):
    workflows = Workflow.objects.filter(trigger=trigger_name, is_active=True)
    for workflow in workflows:
        for action in workflow.actions.all():
            run_action.delay(action.id, entity_id)

@shared_task
def run_action(action_id, entity_id):
    action = WorkflowAction.objects.get(id=action_id)
    # Logic to handle different action types
    if action.action_type == 'SEND_EMAIL':
        print(f"Sending email for {entity_id} with config {action.parameters}")
    elif action.action_type == 'CREATE_TASK':
        print(f"Creating task for {entity_id}")
    # ... more logic
