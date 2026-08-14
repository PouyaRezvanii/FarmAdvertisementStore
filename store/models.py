from django.db import models
from django.contrib.auth.models import User
from .choices import StoreStatusChoices
from location.models import City


class Store(models.Model):
    user = models.OneToOneField(User, on_delete=models.PROTECT, related_name='store')
    city = models.ForeignKey(City, on_delete=models.PROTECT, related_name='stores')
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    status = models.CharField(
        max_length=20, choices=StoreStatusChoices.choices, default=StoreStatusChoices.PENDING
    )
    is_active = models.BooleanField(default=True)
    can_use_brand = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    expired_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Store'
        verbose_name_plural = 'Stores'

