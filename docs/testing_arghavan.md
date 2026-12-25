# Arghavan Testing Documentation

## Run tests

Run all tests using:

    python -m pytest

Run quantity tests separately:

    python -m pytest test_arghavan_quantity.py

## Files

- test_cart.py: Tests for existing shopping cart functions.
- test_arghavan_review.py: Additional tests for the is_empty function.
- test_arghavan_rules.py: Tests for business rules and checkout flow.
- arghavan_rules.py: Contains the business rule functions.
- arghavan_quantity.py: Validates quantities between 1 and 99.
- test_arghavan_quantity.py: Tests normal, boundary, and special quantity cases.

## Cases

### Normal cases
- Shipping cost for 30 is 4.99.
- Shipping cost for 100 is 0.
- A 10% discount on 100 gives 90.

### Quantity cases
- Normal: Quantity 5 is valid.
- Boundary: Quantities 1 and 99 are valid.
- Special: Quantity 0 and string "5" are invalid.

### Boundary cases
- Shipping cost for exactly 50 is 0.
- Shipping cost for 49.99 is 4.99.
- Adult age starts at 18.

### Special cases
- Zero purchase amount.
- 100% discount.
- Zero original price.
- Maximum late fee is 10.

## Individual Homework 9

### Function
`is_valid_quantity(quantity)` checks whether the quantity is an integer between 1 and 99.

### Test Cases
- Normal: 5 is valid.
- Boundary: 1 and 99 are valid.
- Special: 0 and "5" are invalid.