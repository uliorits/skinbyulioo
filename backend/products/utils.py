# products/utils.py
from django.utils.text import slugify
import uuid

def generate_unique_slug(instance, field_name='name', custom_value=None):
    """
    Generates a unique slug for a model instance.
    - field_name: model field to use (default 'name')
    - custom_value: optional string to override field_name value (used for composite slugs like product+variant)
    """
    if custom_value:
        base_slug = slugify(custom_value)
    else:
        base_slug = slugify(getattr(instance, field_name))

    unique_slug = base_slug
    model_class = instance.__class__

    while model_class.objects.filter(slug=unique_slug).exists():
        unique_slug = f"{base_slug}-{uuid.uuid4().hex[:6]}"

    return unique_slug
