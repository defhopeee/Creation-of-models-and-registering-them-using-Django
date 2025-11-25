from django.db import models

class Phone(models.Model):
    name = models.CharField(max_length=200)
    model = models.CharField(max_length=200)
    color = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)  # precise for currency
    quantity = models.PositiveIntegerField()  # ensures non-negative values

    def __str__(self):
        return f"{self.name} - {self.model} ({self.color})"
