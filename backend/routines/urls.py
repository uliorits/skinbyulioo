from django.urls import path
from .views import RoutineListCreateView, RoutineDetailView, RoutineItemCreateView, RoutineItemDetailView

urlpatterns = [
    path('routines/', RoutineListCreateView.as_view(), name='routine-list-create'),
    path('routines/<uuid:pk>/', RoutineDetailView.as_view(), name='routine-detail'),
    path('routines/<uuid:routine_id>/items/', RoutineItemCreateView.as_view(), name='routine-item-create'),
    path('routine-items/<uuid:pk>/', RoutineItemDetailView.as_view(), name='routine-item-detail'),
]
