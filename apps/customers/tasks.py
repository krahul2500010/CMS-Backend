from celery import shared_task
from .models import Lead
from common.ai_services import AIService
import logging

logger = logging.getLogger(__name__)

@shared_task
def process_lead_ai_scoring(lead_id):
    try:
        from .models import Lead
        lead = Lead.objects.get(id=lead_id)
        results = AIService.get_lead_score(lead)
        
        lead.ai_metadata.update(results)
        lead.save()
        
        logger.info(f"AI scoring completed for Lead {lead.id}: {results.get('score')}")
    except Lead.DoesNotExist:
        logger.error(f"Lead {lead_id} not found for AI scoring")
    except Exception as e:
        logger.error(f"Error in lead AI scoring: {str(e)}")
