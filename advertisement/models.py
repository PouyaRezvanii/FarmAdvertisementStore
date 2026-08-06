from django.db import models
from store.models import Store
from .choices import AdvertisementStatusChoices

class Brand(models.Model):
    name = models.CharField(max_length=200, unique=True)
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']
        verbose_name = 'Brand'
        verbose_name_plural = 'Brands'

class Category(models.Model):
    parent = models.ForeignKey('self', on_delete=models.PROTECT, null=True, blank=True,
                               related_name='children')
    name = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'

class Advertisement(models.Model):
    store = models.ForeignKey(Store, on_delete=models.PROTECT, related_name='advertisements')
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='advertisements')
    title = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)
    price = models.PositiveBigIntegerField(default=0)
    status = models.CharField(
        max_length=20, choices=AdvertisementStatusChoices.choices, default=AdvertisementStatusChoices.PENDING)
    brand = models.ManyToManyField(Brand, related_name='advertisements',
                                   blank=True)
    quantity = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    expired_at = models.DateTimeField(null=True, blank=True)


    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Advertisement'
        verbose_name_plural = 'Advertisements'
