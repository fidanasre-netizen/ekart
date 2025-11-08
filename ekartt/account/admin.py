# account/admin.py
from django.contrib import admin
from .models import Product  # Correct class name

admin.site.register(Product)

# Register your models here.
