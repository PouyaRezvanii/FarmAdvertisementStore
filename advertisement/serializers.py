from typing import Any

from rest_framework import serializers
from rest_framework.relations import PrimaryKeyRelatedField

from advertisement.models import Advertisement, Brand, Category


class ListAdvertisementSerializer(serializers.ModelSerializer):
    brand = PrimaryKeyRelatedField(read_only=True, many=True)
    category = PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = Advertisement
        fields = [
            'id', 'store', 'category', 'title', 'created_at', 'description', 'price', 'status', 'brand']
        read_only_fields = ['created_at', 'status']


class CreateAdvertisementSerializer(serializers.ModelSerializer):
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
                        {'brand': 'You can not use a brand when creating an advertisement'}
                    )
        return data

    def validate_brand(self, value):
        if value is None:
            return []
        return value

class BuyAdvertisementSerializer(serializers.Serializer):
    advertisement_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)


    def validate_quantity(self, value):
        if value < 1:
            raise serializers.ValidationError("quantity must be at least 1")
        return value
