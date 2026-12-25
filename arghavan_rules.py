def is_adult(age):
    """Check whether a person is at least 18 years old."""
    return age >= 18


def shipping_cost(total):
    """Calculate shipping cost based on the cart total."""
	# Free shipping at 50 encourages customers to place larger orders.
    if total >= 50:
        return 0
    return 4.99


def final_price(price, discount_percent):
    """Calculate the final price after applying a discount."""
    return round(price * (1 - discount_percent / 100), 2)


def total_price(cart, prices):
    """Calculate the total price of all items in the cart."""
    return sum(prices[item] * qty for item, qty in cart.items())


def late_fee(days):
    """Calculate late fee with a maximum limit of 10."""
    return min(days, 10)

def test_assert_not_equal():
    assert final_price(100, 10) != 100


def test_assert_custom_message():
    assert is_adult(18) is True, "A person aged 18 must be an adult"