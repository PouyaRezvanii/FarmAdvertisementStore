from rest_framework import serializers
from rest_framework.relations import PrimaryKeyRelatedField

from advertisement.models import Advertisement, Brand, Category


class AdvertisementSerializer(serializers.ModelSerializer):
    brand = PrimaryKeyRelatedField(queryset=Brand.objects.all())
    category = PrimaryKeyRelatedField(queryset=Category.objects.all())
    class Meta:
        model = Advertisement
        fields = ['id', 'store', 'category', 'title', 'created_at', 'description', 'price',
                  'status', 'brand', 'updated_at', 'expired_at']
        read_only_fields = ['created_at', 'updated_at', 'expired_at']