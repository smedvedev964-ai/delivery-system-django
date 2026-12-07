from django.contrib import admin

from .models import Restaurant, Category, Product

@admin.register(Restaurant)

class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name','cuisine','is_active')
    search_fields = ('name','cuisine')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Category)

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Product)

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name','restaurant','category','price','is_active')
    list_filter = ('restaurant','category','is_active')
    search_fields = ('name',)
