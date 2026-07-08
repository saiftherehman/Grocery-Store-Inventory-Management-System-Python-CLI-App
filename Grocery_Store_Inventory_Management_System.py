# Grocery Store Inventory Management System
import json
import os
from pathlib import Path
from enum import Enum

class selections(int, Enum):
    ITEM_ADD = 1
    ITEM_SEARCH = 2
    UPDATE_QUANTITY = 3
    UPDATE_PRICE = 4
    DELETE_ITEM = 5
    SHOW_ALL_ITEMS = 6
    EXIT = 7

inventory = []
if (inventory_file := Path("inventory.json")).is_file():
    inventory = json.loads(inventory_file.read_text())


# Add new item
def new_item(item_name: str, category, price, quantity, item_code):
    return {
        "Item Name": item_name.capitalize(),
        "Category": category,
        "Price": price,
        "Quantity": quantity,
        "Item Code": item_code,
    }


# Search item by code
def search_item_by_code(code):
    for item in inventory:
        if item["Item Code"] == code:
            return item
    return None


# Update quantity
def update_quantity(code, qty):
    for item in inventory:
        if item["Item Code"] == code:
            item["Quantity"] += qty
            
            print("Quantity updated!")

    print("Item not found.")


# Update price
def update_price(code, new_price):
    for item in inventory:
        if item["Item Code"] == code:
            item["Price"] = new_price
            save()
            return True
    return False


# Delete item
def delete_item(code):
    global inventory
    inventory = [item for item in inventory if item["Item Code"] != code]
    save()


# save()
def save():
    with open("inventory.json", "w") as file:
        json.dump(inventory, file, indent=4)


while True:
    print("\n-----Grocery Store Inventory Management System-----\n")
    print(
        "1. Add new item",
        "2. Search item (by code)",
        "3. Update quantity",
        "4. Update price",
        "5. Delete item",
        "6. Show all items",
        "7. Exit",
        sep="\n",
    )

    choice = int(input("Choose the option: "))

    if choice == selections.ITEM_ADD:
        item_name = input("Enter the item name: ")
        category = input("Enter the category: ")
        price = float(input("Enter the new price: "))
        quantity = int(input("Enter the quantity: "))
        item_code = int(input("Enter the item code: "))

        inventory.append(new_item(item_name, category, price, quantity, item_code))
        save()
        print("Item added.")

    elif choice == selections.ITEM_SEARCH:
        code = int(input("Enter item code: "))
        result = search_item_by_code(code)
        print(result if result else "Item not found!")

    elif choice == selections.UPDATE_QUANTITY:
        code = int(input("Enter item code: "))
        qty = int(input("Enter qantity of item: "))
        updated = update_quantity(code, qty)
        save()
        

    elif choice == selections.UPDATE_PRICE:
        code = int(input("Enter item code: "))
        new_price = float(input("Enter new price: "))
        updated = update_price(code, new_price)
        print("Price updated" if updated else "Item not found.")

    elif choice == selections.DELETE_ITEM:
        code = int(input("Enter item code: "))
        delete_item(code)
        print("Product deleted! (if existed).")

    elif choice == selections.SHOW_ALL_ITEMS:
        for item in inventory:
            print(item)

    elif choice == selections.EXIT:
        print("Program Ended!")
        break

    else:
        print("Invalid Input. Try again!")
