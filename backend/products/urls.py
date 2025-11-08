# products/urls.py
from django.urls import path

# import views from the views/ subpackage (exact filenames we used earlier)
from .views.product_views import ProductListCreateView, ProductDetailView
from .views.category_views import CategoryListCreateView, CategoryDetailView
from .views.tag_views import TagListCreateView, TagDetailView
from .views.variant_views import VariantListCreateView, VariantDetailView

urlpatterns = [
    # Products
    path('', ProductListCreateView.as_view(), name='product-list-create'),
    path('<uuid:pk>/', ProductDetailView.as_view(), name='product-detail'),

    # Categories
    path('categories/', CategoryListCreateView.as_view(), name='category-list-create'),
    path('categories/<uuid:pk>/', CategoryDetailView.as_view(), name='category-detail'),

    # Tags
    path('tags/', TagListCreateView.as_view(), name='tag-list-create'),
    path('tags/<uuid:pk>/', TagDetailView.as_view(), name='tag-detail'),

    # Variants
    path('variants/', VariantListCreateView.as_view(), name='variant-list-create'),
    path('variants/<uuid:pk>/', VariantDetailView.as_view(), name='variant-detail'),
]
