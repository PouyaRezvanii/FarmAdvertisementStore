from django_filters import rest_framework as filters

from advertisement.models import Advertisement
from store.models import Store

class AdvertisementFilter(filters.FilterSet):

    class Meta:
        model = Advertisement
        fields = ['store_id', 'category_id', 'brand']