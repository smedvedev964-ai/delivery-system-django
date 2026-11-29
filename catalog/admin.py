from django.contrib import admin
from django.templatetags.static import static
from django.utils.html import format_html

from .models import Category, Product, Restaurant


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = (
        "image_preview", "name", "cuisine", "rating", "delivery_policy",
        "delivery_fee", "free_delivery_threshold", "is_active",
    )
    list_filter = ("cuisine", "delivery_policy", "is_active")
    search_fields = ("name", "description", "address")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("image_preview",)
    fieldsets = (
        ("Основная информация", {
            "fields": ("name", "slug", "description", "cuisine", "address", "image", "image_preview", "is_active"),
        }),
        ("Рейтинг и доставка", {
            "fields": (
                "rating", "rating_count", "delivery_min", "delivery_max",
                "delivery_policy", "delivery_fee", "free_delivery_threshold",
            ),
        }),
    )

    @admin.display(description="Фото")
    def image_preview(self, obj):
        source = obj.image.url if obj and obj.image else static("images/placeholders/restaurant.svg")
        return format_html(
            '<img src="{}" alt="" style="width:140px;height:78px;object-fit:cover;border-radius:8px;">',
            source,
        )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active")
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("image_preview", "name", "restaurant", "category", "price", "stock", "is_active")
    list_filter = ("restaurant", "category", "is_active")
    search_fields = ("name", "description")
    readonly_fields = ("image_preview",)
    fieldsets = (
        ("Блюдо", {
            "fields": ("restaurant", "category", "name", "description", "price", "image", "image_preview", "stock", "is_active"),
        }),
    )

    @admin.display(description="Фото")
    def image_preview(self, obj):
        source = obj.image.url if obj and obj.image else static("images/placeholders/dish.svg")
        return format_html(
            '<img src="{}" alt="" style="width:100px;height:72px;object-fit:cover;border-radius:8px;">',
            source,
        )
