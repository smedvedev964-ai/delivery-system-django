from decimal import Decimal
from django.db.models import Q
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from .models import Restaurant, Product, Category

from .cart import (get_cart_lines, cart_add as add_product_to_cart,
                   cart_remove as remove_product_from_cart, cart_set_quantity)

def home(request):
    restaurants = Restaurant.objects.filter(is_active=True)
    q = request.GET.get('q','').strip()
    cuisine = request.GET.get('cuisine','').strip()
    if q:
        restaurants = restaurants.filter(Q(name__icontains=q) | Q(cuisine__icontains=q))
    if cuisine:
        restaurants = restaurants.filter(cuisine=cuisine)
    cuisines = Restaurant.objects.filter(is_active=True).values_list('cuisine',
        flat=True).distinct().order_by('cuisine')
    return render(request,
        'home.html',
        {'restaurants': restaurants,
            'cuisines': cuisines,
            'search_query': q,
            'selected_cuisine': cuisine})

def restaurant_detail(request,slug):
    restaurant = get_object_or_404(Restaurant,slug=slug,is_active=True)
    products = Product.objects.filter(restaurant=restaurant,
        is_active=True).select_related('category')
    q = request.GET.get('q','').strip()
    category = request.GET.get('category','').strip()
    if q:
        products = products.filter(Q(name__icontains=q) | Q(description__icontains=q))
    if category.isdigit():
        products = products.filter(category_id=int(category))
    categories = Category.objects.filter(
        products__restaurant=restaurant, products__is_active=True
    ).distinct()
    return render(request,
        'restaurant_detail.html',
        {'restaurant': restaurant,
            'products': products,
            'categories': categories,
            'search_query': q,
            'selected_category': category})

def product_detail(request,pk):
    product = get_object_or_404(Product,pk=pk,is_active=True,restaurant__is_active=True)
    return render(request,'product_detail.html',{'product': product})

def cart_detail(request):
    lines = get_cart_lines(request)
    return render(request,
        'cart_detail.html',
        {'items': lines,
            'total': sum((x.line_total for x in lines),
                Decimal('0.00'))})

@require_POST
def cart_add(request,pk):
    product = get_object_or_404(Product,pk=pk,is_active=True,restaurant__is_active=True)
    current_lines = get_cart_lines(request)
    if current_lines and any(line.product.restaurant_id != product.restaurant_id for line in current_lines):
        messages.error(request, 'Нельзя объединять блюда разных ресторанов. Сначала очистите корзину.')
    else:
        add_product_to_cart(request,product.pk)
        messages.success(request,f'«{product.name}» добавлено в корзину.')
    target = request.POST.get('next','')
    if target and url_has_allowed_host_and_scheme(target,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure()):
        return redirect(target)
    return redirect('cart_detail')

@require_POST
def cart_remove(request,pk):
    remove_product_from_cart(request,pk)
    return redirect('cart_detail')


@require_POST
def cart_update(request, pk):
    try:
        quantity = int(request.POST.get('quantity', '1'))
    except (TypeError, ValueError):
        quantity = 1
    updated = cart_set_quantity(request, pk, max(0, min(quantity, 99)))
    if updated:
        messages.success(request, 'Количество в корзине обновлено.')
    return redirect('cart_detail')
