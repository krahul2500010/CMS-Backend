from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import LeadViewSet, CustomerViewSet

router = DefaultRouter()
router.register(r'leads', LeadViewSet)
router.register(r'customers', CustomerViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
