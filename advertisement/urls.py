from django.urls import path

from advertisement.views import ListAdvertisementApiView, CreateAdvertisementApiView, BuyAdvertisementApiView

urlpatterns = [
    path('advertisements/', ListAdvertisementApiView.as_view(), name='advertisements'),
    path('create/', CreateAdvertisementApiView.as_view(), name='createAdvertisement'),
    path('buy-advertisement/', BuyAdvertisementApiView.as_view(), name='buy-advertisement'),
]