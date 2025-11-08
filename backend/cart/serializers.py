# cart/serializers.py
from rest_framework import serializers
from .models import Cart, CartItem
from products.models.product import Product
from products.serializers.product_serializer import ProductSerializer  # re-use if available


class CartItemSerializer(serializers.ModelSerializer):
    product = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all())
    product_data = serializers.SerializerMethodField()
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields = ['id', 'product', 'product_data', 'quantity', 'total_price']

    def get_product_data(self, obj):
        return {
            'id': str(obj.product.id),
            'name': obj.product.name,
            'price': str(obj.product.price),
            'slug': getattr(obj.product, 'slug', None),
        }

    def get_total_price(self, obj):
        return obj.total_price()


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    subtotal = serializers.SerializerMethodField()
    total_items = serializers.SerializerMethodField()
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Cart
        fields = ['id', 'user', 'items', 'subtotal', 'total_items', 'created_at', 'updated_at']

    def get_subtotal(self, obj):
        return obj.subtotal()

    def get_total_items(self, obj):
        return obj.total_items()
