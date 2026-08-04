from django.db import models
from .choices import SMSStatusChoices

class SMSMessage(models.Model):
    title = models.CharField(max_length=100, null=True, blank=True)
    message = models.TextField()
    phone = models.CharField(max_length=20)
    staus = models.CharField(max_length=20, choices=SMSStatusChoices.choices, default=SMSStatusChoices.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.message} - {self.phone} - {self.staus} - {self.created_at}"