import uuid
from django.shortcuts import get_object_or_404
from django.contrib.sessions.models import Session
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import Cart, CartItem
from .serializers import CartSerializer, CartItemSerializer
from products.models.product import Product


# ------------------ Helper Functions ------------------
def get_or_create_cart(request):
    """Return a user's cart (authenticated) or session-based cart."""
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
        return cart
    else:
        session_key = request.session.session_key or request.session.create()
        cart, _ = Cart.objects.get_or_create(session_key=session_key, user=None)
        return cart


# ------------------ CART VIEWS ------------------
class ViewCartView(APIView):
    """Retrieve current cart (authenticated or guest)."""
    permission_classes = [AllowAny]

    def get(self, request):
        cart = get_or_create_cart(request)
        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)


class AddToCartView(APIView):
    """Add a product to the cart or increase its quantity."""
    permission_classes = [AllowAny]

    def post(self, request):
        product_id = request.data.get("product_id")
        quantity = int(request.data.get("quantity", 1))

        if not product_id:
            return Response({"error": "product_id is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return Response({"error": "Invalid product_id"}, status=status.HTTP_404_NOT_FOUND)

        cart = get_or_create_cart(request)
        item, created = CartItem.objects.get_or_create(cart=cart, product=product)

        if not created:
            item.quantity += quantity
        else:
            item.quantity = quantity
        item.save()

        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class UpdateCartItemView(APIView):
    """Update quantity of a specific item."""
    permission_classes = [AllowAny]

    def put(self, request, item_id=None):
        cart = get_or_create_cart(request)

        # For guest routes without item_id
        if not item_id:
            product_id = request.data.get("product_id")
            if not product_id:
                return Response({"error": "product_id is required"}, status=status.HTTP_400_BAD_REQUEST)
            item = get_object_or_404(CartItem, cart=cart, product__id=product_id)
        else:
            item = get_object_or_404(CartItem, cart=cart, id=item_id)

        new_quantity = int(request.data.get("quantity", 1))
        if new_quantity <= 0:
            item.delete()
        else:
            item.quantity = new_quantity
            item.save()

        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)


class RemoveCartItemView(APIView):
    """Remove item from cart (by item_id or product_id)."""
    permission_classes = [AllowAny]

    def delete(self, request, item_id=None):
        cart = get_or_create_cart(request)

        # For guest removal via product_id
        if not item_id:
            product_id = request.data.get("product_id")
            if not product_id:
                return Response({"error": "product_id is required"}, status=status.HTTP_400_BAD_REQUEST)
            item = CartItem.objects.filter(cart=cart, product__id=product_id).first()
        else:
            item = CartItem.objects.filter(cart=cart, id=item_id).first()

        if not item:
            return Response({"error": "Item not found"}, status=status.HTTP_404_NOT_FOUND)

        item.delete()
        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ClearCartView(APIView):
    """Clear all items in cart."""
    permission_classes = [AllowAny]

    def post(self, request):
        cart = get_or_create_cart(request)
        cart.items.all().delete()
        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)


class MigrateSessionCartView(APIView):
    """When user logs in, move session cart items to user cart."""
    permission_classes = [IsAuthenticated]

    def post(self, request):
        session_key = request.data.get("session_key")
        if not session_key:
            return Response({"error": "session_key required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            session_cart = Cart.objects.get(session_key=session_key, user=None)
        except Cart.DoesNotExist:
            return Response({"error": "Session cart not found"}, status=status.HTTP_404_NOT_FOUND)

        user_cart, _ = Cart.objects.get_or_create(user=request.user)

        # merge items
        for item in session_cart.items.all():
            user_item, created = CartItem.objects.get_or_create(cart=user_cart, product=item.product)
            if not created:
                user_item.quantity += item.quantity
            else:
                user_item.quantity = item.quantity
            user_item.save()

        session_cart.delete()
        serializer = CartSerializer(user_cart)
        return Response(serializer.data, status=status.HTTP_200_OK)
