from django.db import models
from django.forms import ValidationError

class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()

    def clean(self):
        if self.price < 0:
            raise ValidationError("El precio no puede ser negativo.")

    def __str__(self):
        return self.name   
