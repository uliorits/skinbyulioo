from rest_framework import serializers
from .models import Routine, RoutineItem
from products.serializers.product_serializer import ProductSerializer

class RoutineItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.UUIDField(write_only=True, required=False)  # for assigning existing product

    class Meta:
        model = RoutineItem
        fields = ['id', 'category', 'product', 'product_id', 'notes', 'added_at']

    def create(self, validated_data):
        product_id = validated_data.pop('product_id', None)
        if product_id:
            from ..products.models.product import Product
            validated_data['product'] = Product.objects.get(id=product_id)
        return super().create(validated_data)

class RoutineSerializer(serializers.ModelSerializer):
    items = RoutineItemSerializer(many=True, read_only=True)

    class Meta:
        model = Routine
        fields = ['id', 'user', 'created_at', 'updated_at', 'items']
        read_only_fields = ['user']

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
