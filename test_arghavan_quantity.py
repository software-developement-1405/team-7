from arghavan_quantity import is_valid_quantity


def test_valid_quantity():
    assert is_valid_quantity(5) is True  # Normal case


def test_minimum_quantity():
    assert is_valid_quantity(1) is True  # Boundary case


def test_maximum_quantity():
    assert is_valid_quantity(99) is True  # Boundary case


def test_invalid_quantity():
    assert is_valid_quantity(0) is False  # Special case


def test_invalid_type():
    assert is_valid_quantity("5") is False  # Special case