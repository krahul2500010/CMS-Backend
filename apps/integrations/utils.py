import requests

class BaseAPIClient:
    def __init__(self, base_url, api_key=None):
        self.base_url = base_url
        self.api_key = api_key
        self.session = requests.Session()
        if api_key:
            self.session.headers.update({'Authorization': f'Bearer {api_key}'})

    def request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"
        response = self.session.request(method, url, **kwargs)
        response.raise_for_status()
        return response.json()

class TMSClient(BaseAPIClient):
    """Example client for Transport Management System"""
    def get_shipment_status(self, shipment_id):
        return self.request('GET', f'/shipments/{shipment_id}')

class RMSClient(BaseAPIClient):
    """Example client for Resource Management System"""
    def allocate_resource(self, data):
        return self.request('POST', '/resources/allocate', json=data)
