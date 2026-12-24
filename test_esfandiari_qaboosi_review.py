
from cart import *


def test_add_item_edge_case():
    # Arrange
    cart = {"pen": 2}

    # Act
    result = add_item(cart, "pen", 0)

    # Assert
    assert result == {"pen": 2}


def test_add_item_boundary_case():
    # Arrange
    cart = {}

    # Act
    result = add_item(cart, "pen", 1)

    # Assert
    assert result == {"pen": 1}


def test_late_fee():
    assert late_fee(5) == 5
    assert late_fee(10) == 10
    assert late_fee(15) == 10


def test_checkout_flow():
    # Arrange
    cart = {"book": 5}
    prices = {"book": 15.0}

    # Act
    total = total_price(cart, prices)
    total = final_price(total, 20)

    # Assert
    assert total == 60.0
    assert shipping_cost(total) == 0


def test_checkout_flow_with_discount():
    # Arrange
    cart = {"book": 5}
    prices = {"book": 12.0}

    # Act
    total = total_price(cart, prices)
    total = final_price(total, 20)
    shipping = shipping_cost(total)

    # Assert
    assert total == 48.0
    assert shipping == 4.99
