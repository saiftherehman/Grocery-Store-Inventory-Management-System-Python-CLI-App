# **Grocery Store Inventory Management System (Python CLI App)**

A simple and efficient **Command Line Interface (CLI)** application for managing grocery store inventory.  
This project demonstrates practical use of **Python**, **JSON storage**, **Enums**, and menu‑driven logic to handle everyday inventory operations.

---

## **Features**

- **Add Item**  
  Add new grocery items with name, category, price, quantity, and item code.

- **Search Item**  
  Look up items using their unique item code.

- **Update Quantity**  
  Increase or decrease the quantity of an existing item.

- **Update Price**  
  Modify the price of any item in the inventory.

- **Delete Item**  
  Remove an item from the inventory.

- **Show All Items**  
  Display all stored items in a clean list.

- **Persistent Storage**  
  Inventory is saved in **inventory.json**, automatically created and updated.

---

## **Project Structure**

```
grocery-inventory-system/
│
├── inventory.json          # Auto-generated storage file
├── inventory_system.py     # Main CLI script
└── README.md               # Documentation
```

---

## **How It Works**

### **Data Storage**
All inventory items are stored in a JSON file:

```json
[
  {
    "Item Name": "Milk",
    "Category": "Dairy",
    "Price": 2.5,
    "Quantity": 10,
    "Item Code": 101
  }
]
```

### **Menu System**
The app uses an `Enum` to define menu selections:

```python
class selections(int, Enum):
    ITEM_ADD = 1
    ITEM_SEARCH = 2
    UPDATE_QUANTITY = 3
    UPDATE_PRICE = 4
    DELETE_ITEM = 5
    SHOW_ALL_ITEMS = 6
    EXIT = 7
```

Each menu option triggers a dedicated function.

---

## **Running the Application**

Make sure Python is installed, then run:

```bash
python inventory_system.py
```

You’ll see:

```
-----Grocery Store Inventory Management System-----
1. Add new item
2. Search item (by code)
3. Update quantity
4. Update price
5. Delete item
6. Show all items
7. Exit
```

---

## **Example Usage**

### **Adding an Item**
```
Enter the item name: Sugar
Enter the category: Grocery
Enter the new price: 120
Enter the quantity: 5
Enter the item code: 501
Item added.
```

### **Viewing All Items**
```
{'Item Name': 'Sugar', 'Category': 'Grocery', 'Price': 120.0, 'Quantity': 5, 'Item Code': 501}
```

### **Searching**
```
Enter item code: 501
{'Item Name': 'Sugar', 'Category': 'Grocery', 'Price': 120.0, 'Quantity': 5, 'Item Code': 501}
```

---

## **Code Review Summary**

- Adding items  
- Searching by item code  
- Updating quantity and price  
- Deleting items  
- Saving changes to JSON

## Licence

MIT, see `LICENSE`. Copyright (c) 2026 saiftherehman.
