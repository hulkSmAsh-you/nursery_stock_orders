"""Phase 1: procedural Nursery Stock and Orders application."""

# Plant records are stored by a simple stock ID; each record has variety, size, batch,
# and quantity. Orders reserve stock immediately so it cannot be reserved twice.
stock = {
    "P001": {"variety": "Lavender", "size": "Small", "batch_id": "B101", "quantity": 40},
    "P002": {"variety": "Rose", "size": "Medium", "batch_id": "B102", "quantity": 25},
    "P003": {"variety": "Japanese Maple", "size": "Large", "batch_id": "B103", "quantity": 8},
}
orders = []
next_order_number = 1


def show_stock():
    print("\n--- Available Nursery Stock ---")
    if not stock:
        print("No stock records.")
        return
    for code, plant in stock.items():
        print(f"{code}: {plant['variety']} | {plant['size']} | batch {plant['batch_id']} | {plant['quantity']} available")


def add_stock():
    code = input("Stock ID: ").strip().upper()
    if code in stock:
        print("That stock ID already exists.")
        return
    variety = input("Plant variety: ").strip()
    size = input("Size: ").strip()
    batch_id = input("Batch ID: ").strip()
    try:
        quantity = int(input("Quantity: "))
        if quantity < 0:
            raise ValueError
    except ValueError:
        print("Quantity must be a non-negative whole number.")
        return
    if not all((code, variety, size, batch_id)):
        print("All fields are required.")
        return
    stock[code] = {"variety": variety, "size": size, "batch_id": batch_id, "quantity": quantity}
    print("Stock record added.")


def create_order():
    show_stock()
    code = input("Stock ID to reserve: ").strip().upper()
    if code not in stock:
        print("Stock record not found.")
        return
    try:
        quantity = int(input("Quantity: "))
        if quantity <= 0:
            raise ValueError
    except ValueError:
        print("Quantity must be a positive whole number.")
        return
    if quantity > stock[code]["quantity"]:
        print("Not enough available stock.")
        return
    customer_name = input("Customer name for pickup: ").strip()
    if not customer_name:
        print("Customer/name is required.")
        return
    global next_order_number
    order = {"order_id": next_order_number, "customer_name": customer_name, "stock_id": code, "quantity": quantity}
    orders.append(order)
    stock[code]["quantity"] -= quantity
    next_order_number += 1
    print(f"Order #{order['order_id']} created and stock reserved.")


def show_pickup_list():
    print("\n--- Pickup List ---")
    if not orders:
        print("No orders to prepare.")
        return
    for order in orders:
        plant = stock[order["stock_id"]]
        print(f"Order #{order['order_id']} | {order['customer_name']} | {order['quantity']} x "
              f"{plant['variety']} ({plant['size']}, batch {plant['batch_id']})")


def main():
    while True:
        print("\n=== Nursery Stock and Orders ===")
        print("1. View stock\n2. Add stock\n3. Create order/reserve stock\n4. View pickup list\n5. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            show_stock()
        elif choice == "2":
            add_stock()
        elif choice == "3":
            create_order()
        elif choice == "4":
            show_pickup_list()
        elif choice == "5":
            print("Thank you.")
            break
        else:
            print("Please choose an option from 1 to 5.")


if __name__ == "__main__":
    main()
