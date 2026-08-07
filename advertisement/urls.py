from django.urls import path

from advertisement.views import AdvertisementListApiView

urlpatterns = [
    path('advertisements/', AdvertisementListApiView.as_view(), name='advertisements'),
]