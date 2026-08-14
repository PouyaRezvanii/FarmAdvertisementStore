from django.db import transaction
from django.shortcuts import render
from rest_framework import status
from rest_framework.generics import ListAPIView, RetrieveAPIView, DestroyAPIView, get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response

from store.filters import StoreFilter
from store.serializers import *
from rest_framework.throttling import UserRateThrottle
from django_filters.rest_framework import DjangoFilterBackend


class CreateStoreApiview(APIView):
    permission_classes = (IsAuthenticated,)
    throttle_classes = (UserRateThrottle,)

    def post(self, request, *args, **kwargs):
        serializer = CreateStoreSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)
        return Response({
            "message": "Store successfully created, please wait for admin acceptance.",
            "data": serializer.data
        }, status=status.HTTP_201_CREATED)


class ListStoreApiview(ListAPIView):
    permission_classes = (IsAuthenticated,)
    queryset = Store.objects.all().select_related('city', 'user')
    serializer_class = ListStoreSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = StoreFilter


class DetailStoreApiview(RetrieveAPIView):
    permission_classes = (IsAuthenticated,)
    queryset = Store.objects.all().select_related('city', 'user')
    serializer_class = DetailStoreSerializer


class DeleteStoreApiview(APIView):
    permission_classes = (IsAuthenticated,)

    def delete(self, request, pk, *args, **kwargs):
        store = get_object_or_404(Store, pk=pk, user=request.user)

        if not store.is_active:
            return Response(
                {'message': 'store has already been deleted'},
                status=status.HTTP_400_BAD_REQUEST
            )

        store.is_active = False
        store.save()

        return Response(
            {
                'message': 'store deleted successfully',
            },
            status=status.HTTP_204_NO_CONTENT
        )