inventory = {
    "Laptop": {
        "price": 30000000,
        "quantity": 5
    },

    "Mouse": {
        "price": 500000,
        "quantity": 10
    },

    "Keyboard": {
        "price": 1000000,
        "quantity": 8
    }
}

while True:

    print("\n--- Warehouse Management ---")
    print("1. Show Products")
    print("2. Add Product")
    print("3. Sell Product")
    print("4. Calculate Total Value")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        for name, info in inventory.items():
            print(name)
            print("Price:", info["price"])
            print("Quantity:", info["quantity"])

    elif choice == "2":

        name = input("Enter product name: ")
        price = int(input("Enter price: "))
        quantity = int(input("Enter quantity: "))

        inventory[name] = {
            "price": price,
            "quantity": quantity
        }

        print("Product added successfully!")

    elif choice == "3":

        name = input("Enter product name: ")

        if name in inventory:

            quantity = int(input("Enter quantity to sell: "))

            if 0 < quantity <= inventory[name]["quantity"]:

                inventory[name]["quantity"] -= quantity

                print("Sale completed successfully!")

            else:
                print("Not enough stock!")

        else:
            print("Product not found!")

    elif choice == "4":

        total_value = 0

        for name, info in inventory.items():
            total_value += info["price"] * info["quantity"]

        print("Total Inventory Value:", total_value)

    elif choice == "5":

        print("Goodbye!")
        break

    else:

        print("Invalid choice!")
