from django.db import models
from store.models import Store
from .choices import AdvertisementStatusChoices

class Category(models.Model):
    parent = models.ForeignKey('self', on_delete=models.PROTECT, null=True, blank=True,
                               related_name='children')
    name = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name

class Advertisement(models.Model):
    store = models.ForeignKey(Store, on_delete=models.PROTECT, related_name='advertisements')
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='advertisements')
    title = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)
    price = models.BigIntegerField(default=0)
    status = models.CharField(max_length=20, choices=AdvertisementStatusChoices.choices,
                              default=AdvertisementStatusChoices.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    expired_at = models.DateTimeField(null=True, blank=True)


    def __str__(self):
        return self.title



