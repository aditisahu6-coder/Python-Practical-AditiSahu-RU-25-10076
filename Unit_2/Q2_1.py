# Name: Aditi Sahu
# Roll Number: RU-25-10076
# Unit: 2
# Question Number: 2.1

import math
from datetime import datetime
import billing_utils

inventory = {
    101: {"name": "Notebook", "price": 50, "stock": 20, "category": "Stationery"},
    102: {"name": "Pen", "price": 10, "stock": 50, "category": "Stationery"},
    103: {"name": "Bottle", "price": 150, "stock": 15, "category": "Accessories"},
    104: {"name": "Bag", "price": 500, "stock": 10, "category": "Accessories"}
}

cart = []
purchased_categories = set()
promotional_items = {"Notebook", "Bottle"}

while True:
    print("\n--- RETAIL STORE ---")
    print("1. View Inventory")
    print("2. Add Item to Cart")
    print("3. Generate Bill")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        for code, item in inventory.items():
            print(code, item)

    elif choice == "2":
        code = int(input("Enter product code: "))
        if code in inventory:
            quantity = int(input("Enter quantity: "))
            if 0 < quantity <= inventory[code]["stock"]:
                item = inventory[code]
                cart.append((item["name"], item["price"], quantity))
                purchased_categories.add(item["category"])
                item["stock"] -= quantity
                print("Item added successfully!")
            else:
                print("Invalid quantity or insufficient stock.")
        else:
            print("Product not found.")

    elif choice == "3":
        if not cart:
            print("Cart is empty.")
            continue

        subtotal = billing_utils.calculate_total(cart)
        discount = billing_utils.calculate_discount(subtotal)
        taxable_amount = subtotal - discount
        gst = billing_utils.calculate_gst(taxable_amount)
        final_total = taxable_amount + gst

        print("\n--- INVOICE ---")
        print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

        for name, price, quantity in cart:
            print(name, "x", quantity, "=", price * quantity)

        print("Subtotal:", subtotal)
        print("Discount:", discount)
        print("GST:", gst)
        print("Final Amount:", final_total)

        print("Purchased Categories:", purchased_categories)
        print("Promotional Items:", promotional_items)
        print("Common Items:", purchased_categories & promotional_items)

    elif choice == "4":
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice. Try again.")
