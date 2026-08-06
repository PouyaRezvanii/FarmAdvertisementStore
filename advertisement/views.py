from django.shortcuts import render
from rest_framework import generics

from advertisement.models import Advertisement
from advertisement.serializers import AdvertisementSerializer


class AdvertisementApiView(generics.ListCreateAPIView):
    queryset = Advertisement.objects.all()
    serializer_class = AdvertisementSerializer