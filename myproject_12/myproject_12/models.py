from django.db import models
from django.contrib.auth.models import User

class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# Модель для списків товарів
class ProductList(models.Model):
    LIST_CHOICES = (
        ('main', 'Головні товари'),
        ('top', 'Топ товари'),
    )
    list_type = models.CharField(max_length=10, choices=LIST_CHOICES)
    products = models.ManyToManyField(Product, blank=True)

    def __str__(self):
        return self.list_type
