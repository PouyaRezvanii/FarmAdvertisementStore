from rest_framework import serializers
from advertisement.models import Advertisement


class AdvertisementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Advertisement
        fields = ['id', 'store', 'category', 'title', 'created_at', 'description', 'price',
                  'status', 'brand', 'updated_at', 'expired_at']
        read_only_fields = ['created_at', 'updated_at', 'expired_at']