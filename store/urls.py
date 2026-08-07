from django.urls import path

from store.views import *

urlpatterns = [
    path('create/', StoreCreateApiview.as_view(), name='createStore'),
    path('stores/', StoreListApiview.as_view(), name='stores'),
    path('stores/<int:pk>', StoreDetailApiview.as_view(), name='storeDetail'),
    path('stores/delete/<int:pk>', StoreDeleteApiview.as_view(), name='storeDelete'),
]