# orders/durls.py
from django.urls import path
from . import views

urlpatterns = [
    # Orders
    path('orders/', views.OrderListCreateView.as_view(), name='order-list-create'),
    path('orders/<uuid:pk>/', views.OrderDetailView.as_view(), name='order-detail'),

    # Order Items
    path('order-items/', views.OrderItemListCreateView.as_view(), name='orderitem-list-create'),
    path('order-items/<uuid:pk>/', views.OrderItemDetailView.as_view(), name='orderitem-detail'),

    # Delivery / Logistics
    path('deliveries/', views.DeliveryListCreateView.as_view(), name='delivery-list-create'),
    path('deliveries/<uuid:pk>/', views.DeliveryDetailView.as_view(), name='delivery-detail'),
]
