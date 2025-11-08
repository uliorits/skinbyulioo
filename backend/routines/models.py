from django.db import models
import uuid
from products.models.product import Product
from django.contrib.auth import get_user_model

User = get_user_model()

class Routine(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, related_name='routines', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s routine"

class RoutineItem(models.Model):
    ROUTINE_CATEGORY_CHOICES = [
        ('cleanser', 'Cleanser'),
        ('toner', 'Toner'),
        ('serum', 'Serum'),
        ('moisturizer', 'Moisturizer'),
        ('sunscreen', 'Sunscreen'),
        ('mask', 'Mask'),
        ('eye_care', 'Eye Care'),
        ('other', 'Other')
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    routine = models.ForeignKey(Routine, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    category = models.CharField(max_length=50, choices=ROUTINE_CATEGORY_CHOICES)
    notes = models.TextField(blank=True, null=True)  # Optional user notes
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('routine', 'product', 'category')  # prevent duplicates

    def __str__(self):
        return f"{self.category} - {self.product.name if self.product else 'None'}"
