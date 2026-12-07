from decimal import Decimal

from .cart import get_cart_lines

def cart_context(request):
    lines = get_cart_lines(request)
    return {'cart_lines': lines,
        'cart_count': sum((x.quantity for x in lines)),
        'cart_total': sum((x.line_total for x in lines),
            Decimal('0.00'))}
