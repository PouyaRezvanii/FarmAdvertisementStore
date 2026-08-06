from rest_framework import serializers
from rest_framework.relations import PrimaryKeyRelatedField

from location.models import City
from location.serializers import CitySerializer
from store.models import Store


class StoreSerializer(serializers.ModelSerializer):
    city = CitySerializer(read_only=True)
    city_id = serializers.PrimaryKeyRelatedField(
        queryset=City.objects.all(), source='city', write_only=True
    )
    class Meta:
        model = Store
        fields = ['id', 'user', 'city', 'city_id', 'name', 'phone', 'status', 'created_at', 'updated_at']
        read_only_fields = ['status', 'created_at', 'updated_at']
