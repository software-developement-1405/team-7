"""Shopping cart helpers."""


def add_item(cart, name, qty=1):
    cart[name] = cart.get(name, 0) + qty
    return cart


def total_price(cart, prices):
    total = 0
    for name, qty in cart.items():
        total += prices[name] * qty
    return round(total, 2)


def item_count(cart):
    return sum(cart.values())


def cheapest_price(prices):
    return min(prices.values())

def remove_item(cart, name):
    cart.pop(name, None)
    return cart
def apply_coupon_code(total, code):
    if code == "OFF10":
        return round(total * 0.9, 2)
    elif code == "OFF20":
        return round(total * 0.8, 2)
    else:
        return total

def is_empty(cart):
    return len(cart) == 0

def price_with_vat(total, rate=0.2):
    return round(total * (1 + rate), 2)
