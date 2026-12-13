from django.contrib import admin

from .models import Restaurant, Category, Product
from .forms import RestaurantForm, CategoryForm, ProductForm

@admin.register(Restaurant)

class RestaurantAdmin(admin.ModelAdmin):
    form = RestaurantForm
    list_display = ('name','cuisine','is_active')
    search_fields = ('name','cuisine')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Category)

class CategoryAdmin(admin.ModelAdmin):
    form = CategoryForm
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Product)

class ProductAdmin(admin.ModelAdmin):
    form = ProductForm
    list_display = ('name','restaurant','category','price','is_active')
    list_filter = ('restaurant','category','is_active')
    search_fields = ('name',)
