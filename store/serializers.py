from rest_framework import serializers

import store
from location.models import City
from location.serializers import CitySerializer
from store.models import Store


class StoreListSerializer(serializers.ModelSerializer):
    city = CitySerializer(read_only=True)
    username = serializers.ReadOnlyField(source='user.username')


    class Meta:
        model = Store
        fields = ['id', 'username', 'city', 'name', 'phone', 'status', 'created_at']
        read_only_fields = ['status', 'created_at']


class StoreCreateSerializer(serializers.ModelSerializer):
    city = CitySerializer(read_only=True)

    city_id = serializers.PrimaryKeyRelatedField(
        queryset=City.objects.all(),
        source='city',
        write_only=True
    )
    username = serializers.ReadOnlyField(source='user.username')


    class Meta:
        model = Store
        fields = ['id', 'name', 'phone', 'user', 'username', 'city', 'city_id', 'status', 'created_at', 'updated_at']
        read_only_fields = ['id', 'status', 'created_at', 'updated_at', 'user', 'username']

    def validate(self, data):
        user = self.context['request'].user

        if Store.objects.filter(user=user).exists():
            raise serializers.ValidationError(
                {'user': "شما از قبل فروشگاه دارید"}
            )
        return data

    def validate_phone(self, phone):
        if len(phone) != 11:
            raise serializers.ValidationError('شماره همراه باید ۱۱ رقم باشد.')
        if not phone.isdigit():
            raise serializers.ValidationError('باید از اعداد استفاده کنید.')
        if not phone.startswith('09'):
            raise serializers.ValidationError('شماره تلفن اشتباه است')

        return phone


class StoreDetailSerializer(serializers.ModelSerializer):
    city = CitySerializer(read_only=True)
    username = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = Store
        fields = ['id', 'username', 'city', 'name', 'phone', 'status', 'created_at']

