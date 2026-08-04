from django.db import models
from django.contrib.auth.models import User
from .choices import StoreStatusChoices
from location.models import City

class Brand(models.Model):
    name = models.CharField(max_length=200, unique=True)
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Store(models.Model):
    user = models.ForeignKey(User, on_delete=models.PROTECT, related_name='store')
    city = models.ForeignKey(City, on_delete=models.PROTECT, related_name='stores')
    brand = models.ManyToManyField(Brand, related_name='stores',
                                   blank=True)
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    status = models.CharField(max_length=20, choices=StoreStatusChoices.choices,
                              default=StoreStatusChoices.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    expired_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.name

