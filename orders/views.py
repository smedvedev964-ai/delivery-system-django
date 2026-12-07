from decimal import Decimal
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django import forms
from catalog.cart import get_cart_lines

from .models import Order

class CheckoutForm(forms.Form):
    delivery_address = forms.CharField(label='Адрес доставки',
        max_length=250,
        widget=forms.TextInput(attrs={'class': 'form-control',
            'placeholder': 'Улица, дом, квартира'}))
    comment = forms.CharField(label='Комментарий',
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control',
            'rows': 3}))

@login_required

def checkout(request):
    lines = get_cart_lines(request)
    if not lines:
        messages.info(request,
            'Корзина пуста. Добавьте блюда перед оформлением заказа.')
        return redirect('cart_detail')
    form = CheckoutForm(request.POST or None)
    total = sum((x.line_total for x in lines),Decimal('0.00'))
    if request.method == 'POST' and form.is_valid():
        order = Order.objects.create(customer=request.user,
            delivery_address=form.cleaned_data['delivery_address'],
            comment=form.cleaned_data['comment'],
            total=total)
        order.products.set([x.product for x in lines])
        request.session['cart'] = {}
        request.session.modified = True
        messages.success(request,'Заказ успешно оформлен.')
        return render(request,'orders/success.html',{'order': order})
    return render(request,
        'orders/checkout.html',
        {'form': form,
            'items': lines,
            'total': total})
