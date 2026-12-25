# Workshop 9 - Testing and Documentation

## 1. Running Tests

To run all project tests, use:

```bash
pytest
```

## 2. Test Files

- `test_cart.py`: Tests the existing shopping cart functions.
- `test_esfandiari_qaboosi_review.py`: Tests edge cases, boundary cases, late fees, and checkout integration.

## 3. Test Cases

### Normal Cases
- Adding items to the shopping cart.
- Calculating the total price.
- Applying a discount.

### Boundary Cases
- Adding the first item to an empty cart.
- Checking the late fee at 10 days.
- Checking free shipping at exactly 50 euros.

### Special Cases
- Adding zero items to the cart.
- Returning `None` when finding the most expensive item in an empty cart.
- Limiting late fees to a maximum of 10.

## 4. Integration Tests

The checkout integration tests check the interaction between:
- `total_price()`
- `final_price()`
- `shipping_cost()`

## 5. Test Results

All 13 tests passed successfully using pytest.