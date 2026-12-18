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

def shipping_cost(total):
    return 0 if total >= 50 else 4.99
def clear_cart(cart):
    cart.clear()
    return cart


def most_expensive_item(cart, prices):
    if not cart:
        return None
    return max(cart, key=lambda name: prices[name])

def format_receipt(cart, prices):
    lines = []
    for name, qty in cart.items():
        subtotal = round(prices[name] * qty, 2)
        lines.append(f"{name} x {qty} = {subtotal}")
    lines.append(f"Total: {total_price(cart, prices)}")
    return "\n".join(lines)
