from django.urls import path

from store.views import *

urlpatterns = [
    path('create/', StoreCreateApiview.as_view(), name='createStore'),
]