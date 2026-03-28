from rest_framework import viewsets
from .models import Interaction
from .serializers import InteractionSerializer

class InteractionViewSet(viewsets.ModelViewSet):
    queryset = Interaction.objects.all()
    serializer_class = InteractionSerializer
    filterset_fields = ['type', 'user', 'lead', 'customer']
    search_fields = ['subject', 'content']
