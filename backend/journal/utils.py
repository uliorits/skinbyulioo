from django.utils.text import slugify
import random
import string

def generate_slug(title):
    base_slug = slugify(title)
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
    return f"{base_slug}-{random_str}"
