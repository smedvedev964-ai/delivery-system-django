from types import SimpleNamespace
from decimal import Decimal

from .models import Product

def get_cart_lines(request):
    cart = request.session.get('cart',{})
    ids = [int(k) for k,v in cart.items() if str(k).isdigit() and int(v) > 0]
    products = Product.objects.filter(id__in=ids,
        is_active=True).select_related('restaurant',
            'category')
    result = []
    for product in products:
        quantity = int(cart.get(str(product.id),1))
        result.append(SimpleNamespace(id=product.id,
            product=product,
            quantity=quantity,
            line_total=product.price * quantity))
    return result

def cart_add(request,product_id):
    cart = request.session.get('cart',{})
    key = str(product_id)
    cart[key] = int(cart.get(key,0)) + 1
    request.session['cart'] = cart
    request.session.modified = True

def cart_remove(request,product_id):
    cart = request.session.get('cart',{})
    cart.pop(str(product_id),None)
    request.session['cart'] = cart
    request.session.modified = True
