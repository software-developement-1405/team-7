
from cart import *
from cart import total_price, format_receipt


def test_existing():
    assert add_item({}, "pen", 2) == {"pen": 2}  # Add an item
    assert total_price({"pen": 2}, {"pen": 1.5}) == 3.0  # Calculate total price
    assert item_count({"pen": 2, "book": 1}) == 3  # Count all items
    assert cheapest_price({"pen": 1.5, "book": 12.0}) == 1.5  # Find cheapest price


# Add one test function per story below, for example:
# def test_remove_item():
#     assert remove_item({"pen": 2, "book": 1}, "pen") == {"book": 1}


def test_remove_item():
    assert remove_item({"pen": 2, "book": 1}, "pen") == {"book": 1}  # Remove existing item
    assert remove_item({"pen": 2}, "book") == {"pen": 2}  # Keep cart unchanged if item does not exist


def test_apply_coupon_code():
    assert apply_coupon_code(100, "OFF10") == 90  # Apply 10 percent discount
    assert apply_coupon_code(100, "OFF20") == 80  # Apply 20 percent discount
    assert apply_coupon_code(100, "INVALID") == 100  # Keep original price for invalid coupon


def test_is_empty():
    assert is_empty({}) is True  # Check empty cart
    assert is_empty({"pen": 1}) is False  # Check non-empty cart


def test_shipping_cost():
    assert shipping_cost(49.99) == 4.99  # Shipping cost below 50 euros
    assert shipping_cost(50) == 0  # Free shipping at exactly 50 euros


def test_clear_cart():
    c = clear_cart({"pen": 1})
    assert c == {} and is_empty(c)  # Check that the cart is empty after clearing


def test_most_expensive_item():
    assert most_expensive_item({"pen": 2, "book": 1}, {"pen": 1.5, "book": 12.0}) == "book"  # Find most expensive item
    assert most_expensive_item({}, {"pen": 1.5}) is None  # Return None for empty cart


def test_format_receipt():
    cart = {"pen": 2, "book": 1}  # Prepare cart items
    prices = {"pen": 1.5, "book": 12.0}  # Prepare item prices
    result = format_receipt(cart, prices)  # Generate receipt
    assert result == "pen x 2 = 3.0\nbook x 1 = 12.0\nTotal: 15.0"  # Check receipt content


def test_final_price():
    assert final_price(100, 20) == 80.0  # Apply 20 percent discount
    assert final_price(50, 10) == 45.0  # Apply 10 percent discount
    assert final_price(100, 0) == 100.0  # Check zero discount
    assert final_price(100, 100) == 0.0  # Check full discount
    assert final_price(0, 20) == 0.0  # Check zero original price


def test_checkout_flow():
    total = total_price({"book": 5}, {"book": 15.0})  # Calculate original total
    total = final_price(total, 20)  # Apply discount
    assert total == 60.0  # Check discounted total
    assert shipping_cost(total) == 0  # Check free shipping


def test_checkout_flow_with_shipping():
    total = total_price({"book": 5}, {"book": 12.0})  # Calculate original total
    total = final_price(total, 20)  # Apply discount
    assert total == 48.0  # Check discounted total
    assert shipping_cost(total) == 4.99  # Check shipping fee


if __name__ == "__main__":
    # Run every test function in this file
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
    print("OK")
