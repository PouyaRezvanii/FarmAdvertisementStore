from django.contrib import admin
from django.db.models import Case, When, Value, IntegerField
from advertisement.models import Advertisement, Category, Brand


class AdvertisementAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'store', 'category', 'status', 'created_at')
    list_filter = ('status', 'category')
    search_fields = ('title', 'store__name', 'category__name')
    ordering = ('-created_at', 'status')

    def get_ordering(self, request):
        return [
            Case(
                When(status='ACCEPTED', then=Value(1)),
                When(status='PENDING', then=Value(2)),
                When(status='REJECTED', then=Value(3)),
                default=Value(4),
                output_field=IntegerField()
            ),
            '-created_at'
        ]

admin.site.register(Advertisement, AdvertisementAdmin)

class CategoryAdvertisementAdmin(admin.ModelAdmin):
    list_display = ('name', 'parent',)
    list_filter = ('parent', 'name')
    search_fields = ('name',)

admin.site.register(Category, CategoryAdvertisementAdmin)

class BrandAdvertisementAdmin(admin.ModelAdmin):
    list_display = ('name', 'country',)
    list_filter = ('country',)
    search_fields = ('name',)

admin.site.register(Brand, BrandAdvertisementAdmin)