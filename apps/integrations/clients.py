import requests
import logging

logger = logging.getLogger(__name__)

class BaseIntegrationClient:
    def __init__(self, config):
        self.config = config
        self.headers = {
            'Authorization': f"Bearer {config.api_key}",
            'Content-Type': 'application/json'
        }

    def _request(self, method, endpoint, data=None):
        url = f"{self.config.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        try:
            response = requests.request(method, url, json=data, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Integration error with {self.config.service_name}: {str(e)}")
            raise

class ExternalCMSClient(BaseIntegrationClient):
    def sync_customer(self, customer_data):
        return self._request('POST', '/customers/sync', data=customer_data)

class TMSSyncClient(BaseIntegrationClient):
    def create_ticket(self, ticket_data):
        return self._request('POST', '/tickets', data=ticket_data)
