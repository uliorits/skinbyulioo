from rest_framework import generics, permissions
from .models import Routine, RoutineItem
from .serializers import RoutineSerializer, RoutineItemSerializer

class RoutineListCreateView(generics.ListCreateAPIView):
    serializer_class = RoutineSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Routine.objects.filter(user=self.request.user)

class RoutineDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = RoutineSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Routine.objects.all()

class RoutineItemCreateView(generics.CreateAPIView):
    serializer_class = RoutineItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        routine_id = self.kwargs.get('routine_id')
        routine = Routine.objects.get(id=routine_id, user=self.request.user)
        serializer.save(routine=routine)

class RoutineItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = RoutineItemSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = RoutineItem.objects.all()
