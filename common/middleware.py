from django.utils.deprecation import MiddlewareMixin
import threading

_thread_locals = threading.local()

def get_current_organization():
    return getattr(_thread_locals, 'organization', None)

class TenantMiddleware(MiddlewareMixin):
    def process_request(self, request):
        if request.user.is_authenticated:
            # Set current organization from user
            _thread_locals.organization = getattr(request.user, 'organization', None)
        else:
            _thread_locals.organization = None

    def process_response(self, request, response):
        if hasattr(_thread_locals, 'organization'):
            del _thread_locals.organization
        return response
