from django.db import models
from sms.choices import SMSStatusChoices
from django.contrib.auth.models import User

class SMSMessage(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    title = models.CharField(max_length=100, null=True, blank=True)
    message = models.TextField()
    phone = models.CharField(max_length=20)
    status = models.CharField(max_length=20, choices=SMSStatusChoices.choices, default=SMSStatusChoices.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.message} - {self.phone} - {self.status} - {self.created_at}"

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'SMSMessage'
        verbose_name_plural = 'SMSMessages'