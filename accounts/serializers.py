from typing import Any

from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()

class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'password2')

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user

    def validate(self, attrs: Any) -> Any:
        if attrs.get('password') != attrs.get('password2'):
            raise serializers.ValidationError({'password': 'passwords must match'})

        if User.objects.filter(email=attrs.get('email')).exists():
            raise serializers.ValidationError({'email': 'Email address already registered'})
        return attrs


