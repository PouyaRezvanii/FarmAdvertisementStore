from typing import Any

from rest_framework import serializers
from rest_framework.relations import PrimaryKeyRelatedField

from advertisement.models import Advertisement, Brand, Category


class AdvertisementListSerializer(serializers.ModelSerializer):
    brand = PrimaryKeyRelatedField(read_only=True, many=True)
    category = PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = Advertisement
        fields = [
            'id', 'store', 'category', 'title', 'created_at', 'description', 'price', 'status', 'brand']
        read_only_fields = ['created_at', 'status']


class AdvertisementCreateSerializer(serializers.ModelSerializer):
    brand = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Brand.objects.all(), required=False, allow_null=True)
    category = PrimaryKeyRelatedField(queryset=Category.objects.all())
    can_create_brand = serializers.ReadOnlyField(source='store.can_create_brand')

    class Meta:
        model = Advertisement
        fields = [
            'id', 'store', 'category', 'title', 'created_at', 'description', 'price', 'brand', 'can_create_brand']
        read_only_fields = ['created_at', 'store']

    def validate(self, data):
        request = self.context.get('request')
        if request and hasattr(request.user, 'store'):
            store = request.user.store
            if not store.can_use_brand:
                if data.get('brand') and len(data['brand']) > 0:
                    raise serializers.ValidationError(
                        {'brand': 'شما مجوز فروش برند ندارید.'}
                    )
        return data

    def validate_brand(self, value):
        if value is None:
            return []
        return value