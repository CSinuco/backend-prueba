from rest_framework import viewsets, permissions
from .models import Task
from .serializers import TaskSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = TaskSerializer
    @action(detail=True, methods=['post'])
    def activa(self, request, pk=None):
        task = self.get_object()
        task.state =not task.state
        task.save()
        return Response({'status': 'company state active' if task.state else 'company state unactive'}, status=status.HTTP_200_OK)
