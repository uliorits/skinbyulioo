# cart/urls.py
from django.urls import path
from .views import (
    AddToCartView, ViewCartView, UpdateCartItemView,
    RemoveCartItemView, ClearCartView, MigrateSessionCartView
)

urlpatterns = [
    path('', ViewCartView.as_view(), name='view-cart'),
    path('add/', AddToCartView.as_view(), name='add-to-cart'),
    path('clear/', ClearCartView.as_view(), name='clear-cart'),
    # item-level operations for authenticated users: operate by item_id in URL
    path('item/<uuid:item_id>/', UpdateCartItemView.as_view(), name='update-cart-item'),
    path('item/<uuid:item_id>/remove/', RemoveCartItemView.as_view(), name='remove-cart-item'),
    # guest item endpoints (body-based) reuse same views without item_id
    path('item/', UpdateCartItemView.as_view(), name='update-cart-item-guest'),
    path('item/remove/', RemoveCartItemView.as_view(), name='remove-cart-item-guest'),
    path('migrate/', MigrateSessionCartView.as_view(), name='migrate-session-cart'),
]
