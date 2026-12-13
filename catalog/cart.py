from decimal import Decimal
from types import SimpleNamespace

from .models import Product


def _get_session_cart(request):
    raw_cart = request.session.get('cart', {})
    cart = {}
    if isinstance(raw_cart, dict):
        for key, value in raw_cart.items():
            try:
                product_id, quantity = int(key), int(value)
            except (TypeError, ValueError):
                continue
            if product_id > 0 and quantity > 0:
                cart[str(product_id)] = min(quantity, 99)
    request.session['cart'] = cart
    return cart


def get_cart_lines(request):
    cart = _get_session_cart(request)
    ids = [int(key) for key in cart]
    products = Product.objects.filter(
        id__in=ids, is_active=True, restaurant__is_active=True
    ).select_related('restaurant', 'category')
    result = []
    for product in products:
        quantity = cart[str(product.id)]
        result.append(SimpleNamespace(
            id=product.id, product=product, quantity=quantity,
            line_total=product.price * quantity,
        ))
    # Удаляем из сессии товары, которые были отключены или удалены.
    valid_ids = {str(line.product.id) for line in result}
    cleaned = {key: value for key, value in cart.items() if key in valid_ids}
    if cleaned != cart:
        request.session['cart'] = cleaned
        request.session.modified = True
    return result


def cart_add(request, product_id):
    cart = _get_session_cart(request)
    key = str(product_id)
    cart[key] = min(cart.get(key, 0) + 1, 99)
    request.session['cart'] = cart
    request.session.modified = True


def cart_set_quantity(request, product_id, quantity):
    cart = _get_session_cart(request)
    key = str(product_id)
    # Quantity updates may only affect an item already added through cart_add.
    if key not in cart:
        return False
    if quantity <= 0:
        cart.pop(key, None)
    else:
        cart[key] = min(quantity, 99)
    request.session['cart'] = cart
    request.session.modified = True
    return True


def cart_remove(request, product_id):
    cart = _get_session_cart(request)
    cart.pop(str(product_id), None)
    request.session['cart'] = cart
    request.session.modified = True
