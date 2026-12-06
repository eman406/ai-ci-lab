def add_stock(inventory, item, quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be positive")

    inventory[item] = inventory.get(item, 0) + quantity
    return inventory[item]


def remove_stock(inventory, item, quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be positive")

    if item not in inventory:
        raise ValueError("Item not found")

    if quantity > inventory[item]:
        raise ValueError("Insufficient stock")

    inventory[item] -= quantity
    return inventory[item]


def low_stock(inventory, threshold):
    return {
        item: quantity
        for item, quantity in inventory.items()
        if quantity < threshold
    }
