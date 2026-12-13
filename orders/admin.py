from django.contrib import admin

from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    can_delete = False
    fields = ('product', 'quantity', 'price')
    readonly_fields = ('product', 'quantity', 'price')

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'subtotal', 'delivery_fee', 'total', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('customer__username', 'delivery_address')
    list_editable = ('status',)
    inlines = (OrderItemInline,)
    readonly_fields = ('customer', 'delivery_address', 'comment', 'subtotal', 'delivery_fee', 'total', 'created_at')
    fields = ('customer', 'delivery_address', 'comment', 'subtotal', 'delivery_fee', 'total', 'status', 'created_at')

    def has_add_permission(self, request):
        # Заказ создаётся только через пользовательский сценарий оформления.
        return False

    def has_delete_permission(self, request, obj=None):
        # Заказы не удаляются менеджером: сохраняется история операций.
        return request.user.is_superuser
