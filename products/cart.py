from decimal import Decimal
from .models import Product


CART_SESSION_KEY = 'cart'


def get_cart(session):
    return session.get(CART_SESSION_KEY, {})


def save_cart(session, cart):
    session[CART_SESSION_KEY] = cart
    session.modified = True


def add_to_cart(session, product_id):
    cart = get_cart(session)
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    save_cart(session, cart)


def remove_from_cart(session, product_id):
    cart = get_cart(session)
    key = str(product_id)
    if key in cart:
        del cart[key]
    save_cart(session, cart)


def clear_cart(session):
    if CART_SESSION_KEY in session:
        del session[CART_SESSION_KEY]
        session.modified = True


def get_cart_items(session):
    cart = get_cart(session)
    products = Product.objects.filter(id__in=cart.keys())
    items = []
    total = Decimal('0')
    for product in products:
        quantity = cart[str(product.id)]
        item_total = product.price * quantity
        total += item_total
        items.append({
            'product': product,
            'quantity': quantity,
            'total': item_total,
        })
    return items, total


def cart_count(session):
    return sum(get_cart(session).values())
