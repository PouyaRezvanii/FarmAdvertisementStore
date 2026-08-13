from django.contrib import admin

from sms.models import SMSMessage


class SMSMessageAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'title', 'status', 'created_at')


admin.site.register(SMSMessage, SMSMessageAdmin)