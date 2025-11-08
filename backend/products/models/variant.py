from django.db import models
from ..utils import generate_unique_slug
from .product import Product
import uuid

class Variant(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='variants')
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    stock = models.PositiveIntegerField(default=0)

    def save(self, *args, **kwargs):
        if not self.slug:
            base = f"{self.product.name}-{self.name}"
            self.slug = generate_unique_slug(self, custom_value=base)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.product.name} - {self.name}"
