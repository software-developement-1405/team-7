from cart import *


def test_existing():
    assert add_item({}, "pen", 2) == {"pen": 2}  # add a new item to an empty cart
    assert total_price({"pen": 2}, {"pen": 1.5}) == 3.0  # calculate the total price
    assert item_count({"pen": 2, "book": 1}) == 3  # count all items in the cart
    assert cheapest_price({"pen": 1.5, "book": 12.0}) == 1.5  # find the cheapest item


# Add one test function per story below, for example:
# def test_remove_item():
#     assert remove_item({"pen": 2, "book": 1}, "pen") == {"book": 1}

def test_remove_item():
    assert remove_item({"pen": 2, "book": 1}, "pen") == {"book": 1}  # remove an existing item
    assert remove_item({"pen": 2}, "book") == {"pen": 2}  # keep the cart unchanged if item does not exist


def test_is_empty():
    assert is_empty({}) is True  # empty cart
    assert is_empty({"pen": 1}) is False  # cart contains an item


if __name__ == "__main__":
    # every test_* function in this file runs here
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
    print("OK")