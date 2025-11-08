from django.db import models
from django.contrib.auth.models import User
from account.models import Product

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)  # <-- Make sure this exists

    def __str__(self):
        return f"{self.product.title} ({self.quantity})"
