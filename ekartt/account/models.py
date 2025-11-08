# account/models.py
from django.db import models

class Product(models.Model):  # Correct name
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=100)
    price = models.IntegerField()
    image = models.ImageField(upload_to="productImages")

    CATEGORY_CHOICES = (
        ("Mobile Phone", "Mobile Phone"),
        ("Tablet", "Tablet"),
        ("Laptop", "Laptop"),
    )
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)

