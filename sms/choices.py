from django.db import models

class SMSStatusChoices(models.Model):
    PENDING = 'PENDING'
    SENT = 'SENT'
    FAILED = 'FAILED'