# cart/utils.py
from products.models.product import Product
from .models import Cart, CartItem

SESSION_CART_KEY = 'cart'  # stores dict of product_id -> quantity


def get_session_cart(request):
    """
    Return the cart dict stored in session (product_id -> quantity).
    """
    return request.session.get(SESSION_CART_KEY, {})


def save_session_cart(request, cart_dict):
    request.session[SESSION_CART_KEY] = cart_dict
    request.session.modified = True


def add_to_session_cart(request, product_id, quantity=1):
    cart = get_session_cart(request)
    pid = str(product_id)
    cart[pid] = cart.get(pid, 0) + int(quantity)
    save_session_cart(request, cart)
    return cart


def update_session_cart_item(request, product_id, quantity):
    cart = get_session_cart(request)
    pid = str(product_id)
    if int(quantity) <= 0:
        cart.pop(pid, None)
    else:
        cart[pid] = int(quantity)
    save_session_cart(request, cart)
    return cart


def remove_from_session_cart(request, product_id):
    cart = get_session_cart(request)
    pid = str(product_id)
    if pid in cart:
        del cart[pid]
        save_session_cart(request, cart)
    return cart


def clear_session_cart(request):
    save_session_cart(request, {})
    return {}


def migrate_session_cart_to_user_cart(request, user):
    """
    Move items from session cart into the user's persistent Cart.
    If user has no cart, create one.
    After migration the session cart is cleared.
    """
    session_cart = get_session_cart(request)
    if not session_cart:
        return None

    cart, _ = Cart.objects.get_or_create(user=user)
    for pid, qty in session_cart.items():
        try:
            product = Product.objects.get(pk=pid)
        except Product.DoesNotExist:
            continue
        item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        if not created:
            item.quantity += qty
        else:
            item.quantity = qty
        item.save()

    clear_session_cart(request)
    return cart
