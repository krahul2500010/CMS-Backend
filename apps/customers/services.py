from django.db import transaction
from .models import Lead, Customer

class LeadConversionService:
    @staticmethod
    def convert_to_customer(lead_id):
        with transaction.atomic():
            lead = Lead.objects.select_for_update().get(id=lead_id)
            
            if lead.status == 'CONVERTED':
                raise ValueError("Lead is already converted")
            
            customer = Customer.objects.create(
                lead=lead,
                first_name=lead.first_name,
                last_name=lead.last_name,
                email=lead.email,
                phone=lead.phone,
                company=lead.company,
                assigned_to=lead.assigned_to,
                organization=lead.organization
            )
            
            lead.status = 'CONVERTED'
            lead.save()
            
            return customer
