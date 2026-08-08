from django.urls import path

from store.views import *

urlpatterns = [
    path('create/', CreateStoreApiview.as_view(), name='createStore'),
    path('stores/', ListStoreApiview.as_view(), name='stores'),
    path('stores/<int:pk>', DetailStoreApiview.as_view(), name='storeDetail'),
    path('stores/delete/<int:pk>', DeleteStoreApiview.as_view(), name='storeDelete'),
]