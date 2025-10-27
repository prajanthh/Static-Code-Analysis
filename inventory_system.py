"""
Inventory management system for adding, removing, and saving stock data.
"""

import json
from datetime import datetime
import ast  # for safe evaluation

# Global variable
stock_data = {}


def add_item(item="default", qty=0, logs=None):
    """Add an item with a positive quantity to the inventory."""
    if logs is None:
        logs = []

    # Validate inputs
    if not isinstance(item, str) or not isinstance(qty, int):
        print(f"Invalid input types: item={item}, qty={qty}")
        return
    if qty <= 0:
        print(f"Invalid quantity: {qty}. Quantity must be positive.")
        return

    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")


def remove_item(item, qty):
    """
    Remove a specified quantity of an item from the stock.
    Deletes the item if its quantity drops to zero or below.
    """
    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
    except KeyError:
        print(f"Item '{item}' not found in inventory.")


def get_qty(item):
    """
    Get the quantity of a specific item in the stock.
    """
    return stock_data.get(item, 0)


def load_data(file="inventory.json"):
    """
    Load inventory data from a JSON file.
    """
    global stock_data  # pylint: disable=global-statement
    try:
        with open(file, "r", encoding="utf-8") as f:
            stock_data = json.load(f)
    except FileNotFoundError:
        print("Inventory file not found. Starting with empty stock.")


def save_data(file="inventory.json"):
    """
    Save current inventory data to a JSON file.
    """
    with open(file, "w", encoding="utf-8") as f:
        json.dump(stock_data, f, indent=4)


def print_data():
    """
    Print the current inventory items and their quantities.
    """
    print("\nItems Report")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")


def check_low_items(threshold=5):
    """
    Return a list of items with quantity below the threshold.
    """
    return [item for item, qty in stock_data.items() if qty < threshold]


def main():
    """
    Main execution function for inventory management.
    """
    add_item("apple", 10)
    add_item("banana", -2)
    add_item(123, "ten")  # invalid types, now safely handled
    remove_item("apple", 3)
    remove_item("orange", 1)
    print("Apple stock:", get_qty("apple"))
    print("Low items:", check_low_items())
    save_data()
    load_data()
    print_data()

    # Safe alternative to eval
    safe_code = "{'message': 'literal_eval used safely'}"
    print(ast.literal_eval(safe_code)['message'])


if __name__ == "__main__":
    main()
