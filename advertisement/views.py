from django.db import transaction
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

import advertisement
from advertisement.filters import AdvertisementFilter
from advertisement.models import Advertisement
from advertisement.paginaton import AdsListPagination
from advertisement.serializers import ListAdvertisementSerializer, CreateAdvertisementSerializer, \
    BuyAdvertisementSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class ListAdvertisementApiView(generics.ListAPIView):
    permission_classes = (IsAuthenticated,)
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
    permission_classes = (IsAuthenticated,)
    serializer_class = CreateAdvertisementSerializer

    def perform_create(self, serializer):
        store = self.request.user.store
        serializer.save(store=store, status='PENDING')

    def create(self, request, *args, **kwargs):
        if not hasattr(request.user, 'store'):
            return Response(
                {'error': 'this user has no store'},
                status=status.HTTP_400_BAD_REQUEST
            )
        return super().create(request, *args, **kwargs)


class BuyAdvertisementApiView(APIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = BuyAdvertisementSerializer

    @transaction.atomic
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        advertisement_id = serializer.validated_data['advertisement_id']
        requested_quantity = serializer.validated_data['quantity']

        advertisement = Advertisement.objects.select_for_update().filter(id=advertisement_id).first()
        if not advertisement:
            return Response(status=status.HTTP_404_NOT_FOUND)

        if advertisement.quantity < requested_quantity:
            return Response(status=status.HTTP_400_BAD_REQUEST)

        advertisement.quantity -= requested_quantity
        advertisement.hold += requested_quantity
        total_price = advertisement.price * requested_quantity
        advertisement.save()
        return Response(
            {
                "message": f"{requested_quantity} numbers of ad {advertisement_id} are reserved",
                "unit_price": advertisement.price,
                "total_price": total_price,
            },
            status=status.HTTP_201_CREATED
        )

