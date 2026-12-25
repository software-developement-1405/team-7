from esfandiari_quantity import is_valid_quantity


def test_normal_case():
    assert is_valid_quantity(50) is True


def test_lower_boundary():
    assert is_valid_quantity(1) is True


def test_upper_boundary():
    assert is_valid_quantity(99) is True


def test_special_case():
    assert is_valid_quantity(100) is False