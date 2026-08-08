from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response

from advertisement.filters import AdvertisementFilter
from advertisement.models import Advertisement
from advertisement.paginaton import AdsListPagination
from advertisement.serializers import ListAdvertisementSerializer, CreateAdvertisementSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class ListAdvertisementApiView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    pagination_class = AdsListPagination
    serializer_class = ListAdvertisementSerializer
    filter_backends = (DjangoFilterBackend, SearchFilter, OrderingFilter)
    filterset_class = AdvertisementFilter
    ordering_fields = '-created_at'
    ordering = ('-created_at',)
    search_fields = ('title', 'description')

    def get_queryset(self):
        return Advertisement.objects.filter(
            status='ACCEPTED',
            store__is_active=True,
        ).select_related('category', 'store').prefetch_related('brand')


class CreateAdvertisementApiView(generics.CreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = CreateAdvertisementSerializer

    def perform_create(self, serializer):
        store = self.request.user.store
        serializer.save(store=store, status='PENDING')

    def create(self, request, *args, **kwargs):
        if not hasattr(request.user, 'store'):
            return Response(
                {'error': 'این کاربر فروشگاهی ندارد.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        return super().create(request, *args, **kwargs)
