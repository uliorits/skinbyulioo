import uuid
from django.db import models
from users.models import User


class LogisticsProvider(models.Model):
    """Stores dynamic logistics provider data fetched from APIs."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, unique=True)
    api_slug = models.CharField(max_length=100, help_text="Unique identifier used for API calls")
    base_url = models.URLField(blank=True, null=True)
    logo = models.ImageField(upload_to='providers/logos/', blank=True, null=True)
    supports_pickup = models.BooleanField(default=False)
    supports_door_delivery = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class DeliveryOption(models.Model):
    """Different delivery options per provider and per location."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    provider = models.ForeignKey(LogisticsProvider, on_delete=models.CASCADE, related_name='options')
    location = models.CharField(max_length=150, help_text="City or state name")
    delivery_type = models.CharField(
        max_length=50,
        choices=[
            ('door', 'Door Delivery'),
            ('pickup', 'Pickup Station'),
            ('express', 'Express Delivery'),
        ]
    )
    estimated_days = models.IntegerField(default=3)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available = models.BooleanField(default=True)

    class Meta:
        unique_together = ('provider', 'location', 'delivery_type')

    def __str__(self):
        return f"{self.provider.name} - {self.location} ({self.delivery_type})"


class Delivery(models.Model):
    """User’s selected delivery info when placing an order."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='deliveries')
    selected_option = models.ForeignKey(DeliveryOption, on_delete=models.SET_NULL, null=True, blank=True)
    full_address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20, blank=True, null=True)
    phone_number = models.CharField(max_length=20)
    tracking_id = models.CharField(max_length=100, blank=True, null=True)
    status = models.CharField(
        max_length=50,
        choices=[
            ('pending', 'Pending'),
            ('dispatched', 'Dispatched'),
            ('in_transit', 'In Transit'),
            ('delivered', 'Delivered'),
            ('cancelled', 'Cancelled'),
        ],
        default='pending'
    )

    def __str__(self):
        return f"Delivery for {self.user.email} - {self.status}"
