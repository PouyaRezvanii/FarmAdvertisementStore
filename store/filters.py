from django_filters import rest_framework as filters
from store.models import Store

class StoreFilter(filters.FilterSet):

    class Meta:
        model = Store
        fields = ['city_id']