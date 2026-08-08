from django.urls import path

from advertisement.views import AdvertisementListApiView, AdvertisementCreateApiView

urlpatterns = [
    path('advertisements/', AdvertisementListApiView.as_view(), name='advertisements'),
    path('create/', AdvertisementCreateApiView.as_view(), name='createAdvertisement'),
]