from rest_framework import serializers
from ..models.product import Product
from .category_serializer import CategorySerializer
from .tag_serializer import TagSerializer
from .image_serializer import ImageSerializer
from .variant_serializer import VariantSerializer


class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    images = ImageSerializer(many=True, read_only=True)
    variants = VariantSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'ingredients',
            'description',
            'category',
            'price',
            'tags',
            'images',
            'variants',
            'created_at',
            'updated_at',
        ]
