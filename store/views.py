from django.shortcuts import render
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from store.serializers import *
from rest_framework.throttling import UserRateThrottle


class StoreCreateApiview(APIView):
    permission_classes = [IsAuthenticated]
    throttle_classes = [UserRateThrottle]

    def post(self, request, *args, **kwargs):
        serializer = CreateStoreSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)
        return Response({
            "message": "فروشگاه با موفقیت ثبت شد و در انتظار تأیید مدیر است.",
            "data": serializer.data
        }, status=status.HTTP_201_CREATED)
