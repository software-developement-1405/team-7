from arghavan_rules import is_adult, shipping_cost, final_price, total_price


def test_shipping_cost():
    # Normal cases
    assert shipping_cost(30) == 4.99
    assert shipping_cost(100) == 0

    # Boundary cases
    assert shipping_cost(50) == 0
    assert shipping_cost(49.99) == 4.99

    # Special case
    assert shipping_cost(0) == 4.99
    
def test_is_adult():
    assert is_adult(30) is True  # adult
    assert is_adult(18) is True  # exactly 18 years old
    assert is_adult(17) is False  # under 18
    assert not is_adult(0)  # zero age
    assert is_adult(40) is True, "40 must be considered an adult"


def test_final_price():
    # No discount
    assert final_price(100, 0) == 100

    # Regular discount
    assert final_price(100, 10) == 90

    # Full discount
    assert final_price(100, 100) == 0

    # Zero original price
    assert final_price(0, 20) == 0

    # Decimal price
    assert final_price(49.99, 10) == 44.99

def test_cart_membership():
    cart = {"apple": 2, "milk": 1}
    assert "apple" in cart  # item exists in cart
    assert "bread" not in cart  # item does not exist in cart


def test_total_price():
    # Arrange
    cart = {"pencil": 3}
    prices = {"pencil": 2.0}

    # Act
    result = total_price(cart, prices)

    # Assert
    assert result == 6.0  # calculate total cart price

def test_late_fee():
    from arghavan_rules import late_fee

    assert late_fee(3) == 3  # fee for 3 late days
    assert late_fee(30) == 10  # maximum late fee is 10
    
def test_checkout_flow():
    # Arrange
    cart = {"book": 5}
    prices = {"book": 15}

    # Act
    total = total_price(cart, prices)
    discounted = final_price(total, 20)
    shipping = shipping_cost(discounted)

    # Assert
    assert total == 75
    assert discounted == 60
    assert shipping == 0


def test_checkout_flow_with_shipping_fee():
    # Arrange
    cart = {"book": 5}
    prices = {"book": 12}

    # Act
    total = total_price(cart, prices)
    discounted = final_price(total, 20)
    shipping = shipping_cost(discounted)

    # Assert
    assert total == 60
    assert discounted == 48
    assert shipping == 4.99

def test_assert_not_equal():
    assert final_price(100, 10) != 100


def test_assert_custom_message():
    assert is_adult(18) is True, "A person aged 18 must be an adult"