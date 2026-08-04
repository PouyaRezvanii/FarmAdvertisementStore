from sms.models import SMSMessage
from rest_framework import serializers


class SMSMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = SMSMessage
        fields = ['id', 'user', 'title', 'message', 'phone', 'status', 'created_at']
        read_only_fields = ['status', 'created_at']