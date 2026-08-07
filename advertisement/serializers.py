from rest_framework import serializers
from rest_framework.relations import PrimaryKeyRelatedField

from advertisement.models import Advertisement, Brand, Category


class AdvertisementListSerializer(serializers.ModelSerializer):
    brand = PrimaryKeyRelatedField(read_only=True, many=True)
    category = PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = Advertisement
        fields = ['id', 'store', 'category', 'title', 'created_at', 'description', 'price',
                  'status', 'brand']
        read_only_fields = ['created_at', 'status']