from django.utils import timezone
from datetime import timedelta

class SLAService:
    PRIORITY_SLA_MAP = {
        'LOW': timedelta(days=3),
        'MEDIUM': timedelta(days=1),
        'HIGH': timedelta(hours=4),
        'CRITICAL': timedelta(hours=1),
    }

    @staticmethod
    def calculate_sla_deadline(priority):
        delay = SLAService.PRIORITY_SLA_MAP.get(priority, timedelta(days=1))
        return timezone.now() + delay

    @staticmethod
    def process_escalations():
        from .models import Task
        overdue_tasks = Task.objects.filter(
            sla_deadline__lt=timezone.now(),
            status__in=['TODO', 'IN_PROGRESS'],
            is_escalated=False
        )
        for task in overdue_tasks:
            task.is_escalated = True
            task.escalation_level += 1
            task.save()
            # Logic for notifications would be triggered here
            print(f"Escalated Task: {task.id} (Level {task.escalation_level})")
