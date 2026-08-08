from django.contrib import admin

from store.models import Store

class StoreAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'phone', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'user__username', 'phone')
    list_editable = ('is_active', 'phone')
    ordering = ('-created_at',)
    list_per_page = 20
    fieldsets = (
        ('اطلاعات اصلی فروشگاه', {
            'fields': ('name', 'city', 'phone', 'user', )
        }),
        ('وضعیت و زمان', {
            'fields': ('status', 'can_use_brand', 'is_active', 'created_at', 'updated_at', 'expired_at'),
            'classes': ('collapse',),
        }),
    )
    readonly_fields = ('created_at', 'updated_at')

admin.site.register(Store, StoreAdmin)

