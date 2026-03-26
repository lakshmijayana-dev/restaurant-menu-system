menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}


print("\n===== MENU =====")

categories = ["Starters", "Mains", "Desserts"]

for cat in categories:
    print(f"\n--- {cat} ---")
    for item, details in menu.items():
        if details["category"] == cat:
            status = "Available" if details["available"] else "Unavailable"
            print(f"{item} ₹{details['price']} [{status}]")

print("\n===== MENU ANALYSIS =====")

# Total items
print("Total items:", len(menu))

# Available items
available_count = sum(1 for item in menu if menu[item]["available"])
print("Available items:", available_count)

# Most expensive item
max_item = max(menu.items(), key=lambda x: x[1]["price"])
print("Most expensive:", max_item[0], max_item[1]["price"])

# Items under 150
print("Items under ₹150:")
for item, details in menu.items():
    if details["price"] < 150:
        print(item, details["price"])  

cart = [] 

def add_item(item_name, quantity):
    if item_name not in menu:
        print("Item does not exist")
        return

    if not menu[item_name]["available"]:
        print("Item not available")
        return

    for item in cart:
        if item["item"] == item_name:
            item["quantity"] += quantity
            print(f"Updated {item_name}")
            return   

    cart.append({
        "item": item_name,
        "quantity": quantity,
        "price": menu[item_name]["price"]
    })
    print(f"Added {item_name}")

# ===== CART OPERATIONS =====

cart = []

def add_item(item_name, quantity):
    if item_name not in menu:
        print("Item does not exist")
        return

    if not menu[item_name]["available"]:
        print("Item not available")
        return

    for item in cart:
        if item["item"] == item_name:
            item["quantity"] += quantity
            print(f"Updated {item_name}")
            return

    cart.append({
        "item": item_name,
        "quantity": quantity,
        "price": menu[item_name]["price"]
    })
    print(f"Added {item_name}")


def remove_item(item_name):
    for item in cart:
        if item["item"] == item_name:
            cart.remove(item)
            print(f"Removed {item_name}")
            return
    print("Item not in cart")


def update_quantity(item_name, quantity):
    for item in cart:
        if item["item"] == item_name:
            item["quantity"] = quantity
            print(f"Updated {item_name}")
            return
    print("Item not found")


print("\n===== CART OPERATIONS =====")

add_item("Paneer Tikka", 2)
add_item("Gulab Jamun", 1)
add_item("Paneer Tikka", 1)
add_item("Mystery Burger", 1)
add_item("Chicken Wings", 1)
remove_item("Gulab Jamun")


print("\n===== ORDER SUMMARY =====")

subtotal = 0

for item in cart:
    total = item["quantity"] * item["price"]
    subtotal += total
    print(f"{item['item']} x{item['quantity']} = ₹{total}")

print("Subtotal =", subtotal)

import copy

# Sample inventory (you can use your own)
inventory = {
    "Paneer Tikka": {"price": 250, "stock": 10, "reorder_level": 3},
    "Burger": {"price": 120, "stock": 5, "reorder_level": 2},
    "Pizza": {"price": 300, "stock": 8, "reorder_level": 4}
}

# Sample final cart from Task 2
final_cart = {
    "Paneer Tikka": 3,
    "Burger": 6   # more than stock (to test warning)
}

# ✅ 1. Deep Copy
inventory_backup = copy.deepcopy(inventory)

# Change one value to prove copy works
inventory["Paneer Tikka"]["stock"] = 5

print("Original after change:", inventory)
print("Backup (unchanged):", inventory_backup)

# Restore inventory
inventory = copy.deepcopy(inventory_backup)

print("\nRestored Inventory:", inventory)

# ✅ 2. Deduct stock
for item, qty in final_cart.items():
    if item in inventory:
        available = inventory[item]["stock"]

        if qty > available:
            print(f"⚠️ Only {available} {item} available, deducting that only.")
            inventory[item]["stock"] = 0
        else:
            inventory[item]["stock"] -= qty

# ✅ 3. Reorder Alert
print("\nReorder Alerts:")
for item, details in inventory.items():
    if details["stock"] <= details["reorder_level"]:
        print(f"⚠️ Reorder Alert: {item} – Only {details['stock']} left (reorder level: {details['reorder_level']})")

# ✅ 4. Print both
print("\nFinal Inventory:", inventory)
print("\nBackup Inventory:", inventory_backup)
# Sample sales_log
sales_log = {
    "2025-01-01": [
        {"order_id": 1, "items": ["Paneer Tikka", "Garlic Naan"], "total": 220.0},
        {"order_id": 2, "items": ["Gulab Jamun", "Veg Soup"], "total": 210.0}
    ],
    "2025-01-02": [
        {"order_id": 3, "items": ["Pizza"], "total": 300.0},
        {"order_id": 4, "items": ["Burger", "Fries"], "total": 180.0}
    ]
}

# ✅ 1. Total revenue per day
revenue_per_day = {}

for date, orders in sales_log.items():
    total = 0
    for order in orders:
        total += order["total"]
    revenue_per_day[date] = total

print("Revenue per day:", revenue_per_day)

# ✅ 2. Best-selling day
best_day = max(revenue_per_day, key=revenue_per_day.get)
print("Best-selling day:", best_day)

# ✅ 3. Most ordered item
item_count = {}

for orders in sales_log.values():
    for order in orders:
        for item in order["items"]:
            item_count[item] = item_count.get(item, 0) + 1

most_ordered = max(item_count, key=item_count.get)
print("Most ordered item:", most_ordered)

# ✅ 4. Add new day
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0}
]

# Recalculate revenue
print("\nAfter adding new day:")
revenue_per_day = {}

for date, orders in sales_log.items():
    total = sum(order["total"] for order in orders)
    revenue_per_day[date] = total

print("Updated Revenue:", revenue_per_day)

best_day = max(revenue_per_day, key=revenue_per_day.get)
print("Updated Best Day:", best_day)

# ✅ 5. Numbered orders using enumerate
print("\nAll Orders:")

count = 1
for date, orders in sales_log.items():
    for order in orders:
        print(f"{count}. [{date}] Order #{order['order_id']} - ₹{order['total']} - Items: {', '.join(order['items'])}")
        count += 1   