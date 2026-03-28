import requests
import json
from .models import Webhook
from celery import shared_task

class WebhookService:
    @staticmethod
    def trigger_webhook(org, event_type, payload):
        webhooks = Webhook.objects.filter(organization=org, event_type=event_type, is_active=True)
        for webhook in webhooks:
            send_webhook_request.delay(webhook.id, payload)

@shared_task
def send_webhook_request(webhook_id, payload):
    from .models import Webhook
    try:
        webhook = Webhook.objects.get(id=webhook_id)
        headers = {'Content-Type': 'application/json'}
        if webhook.secret_token:
            headers['X-Webhook-Secret'] = webhook.secret_token
            
        response = requests.post(webhook.target_url, data=json.dumps(payload), headers=headers, timeout=10)
        # Log result
    except Exception as e:
        print(f"Webhook failed: {str(e)}")
