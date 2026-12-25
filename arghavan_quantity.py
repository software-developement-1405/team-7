def is_valid_quantity(quantity):
    """Check whether quantity is an integer between 1 and 99."""
    return isinstance(quantity, int) and 1 <= quantity <= 99