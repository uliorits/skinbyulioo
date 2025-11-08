from django.contrib import admin
from .models.product import Product
from .models.category import Category
from .models.tag import Tag
from .models.image import Image
from .models.variant import Variant

admin.site.register(Product)
admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(Image)
admin.site.register(Variant)
