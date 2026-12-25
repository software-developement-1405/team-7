from cart import is_empty


def test_is_empty_with_multiple_items():
    assert is_empty({"book": 2, "pen": 1}) is False  # cart contains multiple items
