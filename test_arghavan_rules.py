from arghavan_rules import is_adult, shipping_cost, final_price, total_price


def test_shipping_cost():
    assert shipping_cost(30) == 4.99  # normal shipping fee
    assert shipping_cost(100) == 0  # free shipping
    assert shipping_cost(50) == 0  # minimum free shipping limit
    assert shipping_cost(49.99) == 4.99  # just below free shipping limit
    assert shipping_cost(0) == 4.99  # zero purchase amount


def test_is_adult():
    assert is_adult(30) is True  # adult
    assert is_adult(18) is True  # exactly 18 years old
    assert is_adult(17) is False  # under 18
    assert not is_adult(0)  # zero age
    assert is_adult(40) is True, "40 must be considered an adult"


def test_final_price():
    assert final_price(100, 0) == 100  # no discount
    assert final_price(100, 10) == 90  # 10 percent discount
    assert final_price(100, 100) == 0  # full discount
    assert final_price(0, 20) == 0  # zero original price
    assert final_price(80, 10) != 80  # discounted price is not original price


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