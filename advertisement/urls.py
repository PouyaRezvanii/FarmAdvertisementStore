from django.urls import path

from advertisement.views import ListAdvertisementApiView, CreateAdvertisementApiView

urlpatterns = [
    path('advertisements/', ListAdvertisementApiView.as_view(), name='advertisements'),
    path('create/', CreateAdvertisementApiView.as_view(), name='createAdvertisement'),
]