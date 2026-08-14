from rest_framework import serializers

import store
from location.models import City
from location.serializers import CitySerializer
from store.models import Store


class ListStoreSerializer(serializers.ModelSerializer):
    city = CitySerializer(read_only=True)
    username = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = Store
        fields = ['id', 'username', 'city', 'name', 'phone', 'status', 'created_at']
        read_only_fields = ['status', 'created_at']


class CreateStoreSerializer(serializers.ModelSerializer):
    city = CitySerializer(read_only=True)
    city_id = serializers.PrimaryKeyRelatedField(
        queryset=City.objects.all(), source='city', write_only=True)
    username = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = Store
        fields = ['id', 'name', 'phone', 'user', 'username', 'city', 'city_id', 'status', 'created_at', 'updated_at']
        read_only_fields = ['id', 'status', 'created_at', 'updated_at', 'user', 'username']

    def validate(self, data):
        user = self.context['request'].user

        if Store.objects.filter(user=user).exists():
            raise serializers.ValidationError(
                {'user': "You have already created a store with this username"}
            )
        return data

    def validate_phone(self, phone):
        if len(phone) != 11:
            raise serializers.ValidationError('phone number must be 11 digits')
        if not phone.isdigit():
            raise serializers.ValidationError('You have to enter digits')
        if not phone.startswith('09'):
            raise serializers.ValidationError('phone number must start with 09')

        return phone


class DetailStoreSerializer(serializers.ModelSerializer):
    city = CitySerializer(read_only=True)
    username = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = Store
        fields = ['id', 'username', 'city', 'name', 'phone', 'status', 'created_at']

