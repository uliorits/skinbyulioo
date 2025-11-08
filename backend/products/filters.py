import django_filters
from .models.product import Product
from .models.category import Category
from .models.tag import Tag
from .models.variant import Variant

class ProductFilter(django_filters.FilterSet):
    # You can filter by:
    name = django_filters.CharFilter(field_name='name', lookup_expr='icontains')
    category = django_filters.ModelChoiceFilter(queryset=Category.objects.all())
    tags = django_filters.ModelMultipleChoiceFilter(queryset=Tag.objects.all())
    min_price = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    created_after = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='gte')
    created_before = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='lte')

    class Meta:
        model = Product
        fields = [
            'name',
            'category',
            'tags',
            'min_price',
            'max_price',
            'created_after',
            'created_before'
        ]
