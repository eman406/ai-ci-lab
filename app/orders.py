
def parse_orders(lines):
    """Turn order lines into a list of dictionaries."""
    orders = []

    for line in lines:
        parts = line.strip().split(",")

        if len(parts) != 4:
            raise ValueError("Invalid order format")

        order = {
            "id": int(parts[0]),
            "item": parts[1],
            "qty": int(parts[2]),
            "price": float(parts[3])
        }

        orders.append(order)

    return orders


def order_total(order):
    """Return qty multiplied by price, rounded to 2 decimals."""
    # Calculate the final order amount.
    return round(order["qty"] * order["price"], 2)
