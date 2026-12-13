from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from catalog.cart import get_cart_lines
from .models import Order, OrderItem
from .forms import CheckoutForm


@login_required
def checkout(request):
    lines = get_cart_lines(request)
    if not lines:
        messages.info(request, 'Корзина пуста. Добавьте блюда перед оформлением заказа.')
        return redirect('cart_detail')

    restaurant_ids = {line.product.restaurant_id for line in lines}
    if len(restaurant_ids) != 1:
        messages.error(request, 'В одном заказе могут быть блюда только из одного ресторана.')
        return redirect('cart_detail')

    restaurant = lines[0].product.restaurant
    subtotal = sum((line.line_total for line in lines), Decimal('0.00'))
    delivery_fee = restaurant.delivery_fee
    total = subtotal + delivery_fee
    form = CheckoutForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        # Заказ и его позиции создаются атомарно: либо сохраняется всё, либо ничего.
        with transaction.atomic():
            order = Order.objects.create(
                customer=request.user,
                delivery_address=form.cleaned_data['delivery_address'],
                comment=form.cleaned_data['comment'],
                subtotal=subtotal,
                delivery_fee=delivery_fee,
                total=total,
            )
            OrderItem.objects.bulk_create([
                OrderItem(order=order, product=line.product,
                          quantity=line.quantity, price=line.product.price)
                for line in lines
            ])
            request.session['cart'] = {}
            request.session.modified = True
        messages.success(request, 'Заказ успешно оформлен.')
        # POST/Redirect/GET предотвращает повторное создание заказа при обновлении.
        return redirect('orders:success', pk=order.pk)

    return render(request, 'orders/checkout.html', {
        'form': form, 'items': lines, 'subtotal': subtotal,
        'delivery_fee': delivery_fee, 'total': total,
    })


@login_required
def my_orders(request):
    # Фильтрация по request.user не позволяет просматривать чужие заказы.
    orders = Order.objects.filter(customer=request.user).prefetch_related('items__product')
    return render(request, 'orders/mine.html', {'orders': orders})


@login_required
def order_success(request, pk):
    order = get_object_or_404(Order, pk=pk, customer=request.user)
    return render(request, 'orders/success.html', {'order': order})
