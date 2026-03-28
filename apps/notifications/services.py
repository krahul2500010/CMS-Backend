from .models import Notification, NotificationTemplate
from django.core.mail import send_mail
from django.template import Template, Context
from celery import shared_task

class NotificationService:
    @staticmethod
    def notify(user, event_type, context=None):
        template = NotificationTemplate.objects.filter(name=event_type, is_active=True).first()
        if not template:
            return
            
        ctx = Context(context or {})
        subject = Template(template.subject).render(ctx)
        body_text = Template(template.body_text).render(ctx)
        
        Notification.objects.create(
            organization=user.organization,
            recipient=user,
            channel='EMAIL',
            subject=subject,
            message=body_text,
            metadata=context or {}
        )
        
        send_email_task.delay(user.email, subject, body_text)

@shared_task
def send_email_task(recipient_email, subject, message):
    send_mail(
        subject,
        message,
        'noreply@cms-platform.com',
        [recipient_email],
        fail_silently=False,
    )
