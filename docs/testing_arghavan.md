# Arghavan Homework 9

## Quantity Validation

### Function
`is_valid_quantity(quantity)` checks whether the quantity is an integer between 1 and 99.

### Test Cases
- Normal: 5 is valid.
- Boundary: 1 and 99 are valid.
- Special: 0 and "5" are invalid.

### Run Tests
`python -m pytest test_arghavan_quantity.py`