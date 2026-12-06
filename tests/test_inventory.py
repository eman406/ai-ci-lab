import pytest

from app.inventory import add_stock, remove_stock, low_stock


@pytest.mark.core
def test_add_new_stock():
    inventory = {}
    assert add_stock(inventory, "pen", 10) == 10


@pytest.mark.core
def test_add_existing_stock():
    inventory = {"pen": 10}
    assert add_stock(inventory, "pen", 5) == 15


@pytest.mark.core
def test_remove_stock():
    inventory = {"pen": 10}
    assert remove_stock(inventory, "pen", 4) == 6


def test_remove_more_than_available():
    inventory = {"pen": 5}

    with pytest.raises(ValueError):
        remove_stock(inventory, "pen", 10)


def test_low_stock():
    inventory = {
        "pen": 3,
        "book": 20,
        "pencil": 2
    }

    assert low_stock(inventory, 5) == {
        "pen": 3,
        "pencil": 2
    }


def test_add_invalid_quantity():
    inventory = {}

    with pytest.raises(ValueError):
        add_stock(inventory, "pen", 0)


def test_remove_missing_item():
    inventory = {}

    with pytest.raises(ValueError):
        remove_stock(inventory, "pen", 2)
