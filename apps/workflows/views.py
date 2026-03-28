from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import WorkflowTemplate, WorkflowState, WorkflowTransition, WorkflowInstance
from .serializers import (
    WorkflowTemplateSerializer, WorkflowStateSerializer, 
    WorkflowTransitionSerializer, WorkflowInstanceSerializer
)
from .services import WorkflowService

class WorkflowTemplateViewSet(viewsets.ModelViewSet):
    queryset = WorkflowTemplate.objects.all()
    serializer_class = WorkflowTemplateSerializer

class WorkflowInstanceViewSet(viewsets.ModelViewSet):
    queryset = WorkflowInstance.objects.all()
    serializer_class = WorkflowInstanceSerializer

    @action(detail=True, methods=['post'])
    def trigger(self, request, pk=None):
        instance = self.get_object()
        event = request.data.get('event')
        if not event:
            return Response({"error": "Event name is required"}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            WorkflowService.trigger_event(instance, event, context=request.data.get('context'))
            return Response(WorkflowInstanceSerializer(instance).data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
