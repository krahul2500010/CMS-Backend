from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RevenueRecordViewSet, KPIViewSet, ReportViewSet

router = DefaultRouter()
router.register(r'revenue', RevenueRecordViewSet)
router.register(r'kpis', KPIViewSet)
router.register(r'reports', ReportViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
