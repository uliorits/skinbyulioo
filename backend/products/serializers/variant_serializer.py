from rest_framework import serializers
from ..models.variant import Variant

class VariantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Variant
        fields = ['id', 'product', 'name', 'price', 'stock']
