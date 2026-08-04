from django.db import models

class StoreStatusChoices(models.TextChoices):
    PENDING = 'PENDING'
    ACCEPTED = 'ACCEPTED'
    REJECTED = 'REJECTED'
    CANCELED = 'CANCELED'
    EXPIRED = 'EXPIRED'

