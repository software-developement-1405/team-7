"""Shopping cart helpers."""


def add_item(cart, name, qty=1):
    cart[name] = cart.get(name, 0) + qty
    return cart


def total_price(cart, prices):
    """Calculate the total price of all items in the cart."""
    total = 0
    for name, qty in cart.items():
        total += prices[name] * qty
    return round(total, 2)


def item_count(cart):
    return sum(cart.values())
    """Remove an item from the cart."""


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
    """Calculate the final price after applying a discount."""
    # Free shipping starts at exactly 50 euros (company rule)
    return 0 if total >= 50 else 4.99

def clear_cart(cart):
    cart.clear()
    return cart


def most_expensive_item(cart, prices):
    if not cart:
        return None
    return max(cart, key=lambda name: prices[name])

def format_receipt(cart, prices):
    """Return a formatted receipt showing each item and the total price."""
    lines = []
    for name, qty in cart.items():
        subtotal = round(prices[name] * qty, 2)
        lines.append(f"{name} x {qty} = {subtotal}")
    lines.append(f"Total: {total_price(cart, prices)}")
    return "\n".join(lines)

def late_fee(days):
    """Return the late fee based on the number of overdue days."""
    return min(days, 10)


def final_price(price, discount_percent):
    """Calculate the final price after applying a discount."""
    return round(price * (1 - discount_percent / 100), 2)
