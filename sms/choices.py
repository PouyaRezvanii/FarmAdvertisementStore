from django.db import models

class SMSStatusChoices(models.TextChoices):
    PENDING = 'PENDING'
    SENT = 'SENT'
    FAILED = 'FAILED'