from django.contrib import admin

from .models import Order

@admin.register(Order)

class OrderAdmin(admin.ModelAdmin):
    list_display = ('id','customer','total','status','created_at')
    list_filter = ('status','created_at')
    search_fields = ('customer__username','delivery_address')
    list_editable = ('status',)
    filter_horizontal = ('products',)
