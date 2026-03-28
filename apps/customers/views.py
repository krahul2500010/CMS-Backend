from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Lead, Customer
from .serializers import LeadSerializer, CustomerSerializer, LeadConvertSerializer
from .services import LeadConversionService

class LeadViewSet(viewsets.ModelViewSet):
    queryset = Lead.objects.all()
    serializer_class = LeadSerializer
    filterset_fields = ['status', 'assigned_to', 'source']
    search_fields = ['first_name', 'last_name', 'email', 'company']

    @action(detail=True, methods=['post'])
    def convert(self, request, pk=None):
        try:
            customer = LeadConversionService.convert_to_customer(pk)
            return Response(CustomerSerializer(customer).data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    filterset_fields = ['assigned_to', 'is_active']
    search_fields = ['first_name', 'last_name', 'email', 'company']
