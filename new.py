# 🏪 Grocery Store Management System
# Beginner to Medium Level Version

def grocerystore():
    store_items = {
        "apple": {"price": 100, "quantity": 50},
        "banana": {"price": 80, "quantity": 150},
    }

    print("Welcome to Grocery Store Management System!")
    print("Press 1 for CRUD Operation")
    print("Press 2 for Shopping")
    print("Press 3 for Exit")

    while True:
        try:
            user = int(input("\nEnter your number: "))

            # ---------------- CRUD MENU ----------------
            if user == 1:
                print("\nMain Menu:")
                print("1. Add Item")
                print("2. View All Items")
                print("3. Update Item")
                print("4. Search Item")
                print("5. Back to Main Menu")
                print("6. for Exits")

                user_m = int(input("Enter your choice: "))

                # Add Product
                if user_m == 1:
                    product = input("Enter your product name: ").lower()
                    if product in store_items:
                        print("⚠️ Product already exists! Use update option instead.")
                    else:
                        product_price = int(input("Enter product price: "))
                        product_quantity = int(input("Enter product quantity: "))
                        store_items[product] = {
                            "price": product_price,
                            "quantity": product_quantity
                        }
                        print(f"✅ {product} added successfully!")

                # View All Products
                elif user_m == 2:
                    print("\n📦 Available Products:")
                    for name, info in store_items.items():
                        print(f"{name.title()} — Price: {info['price']} | Quantity: {info['quantity']}")

                # Update Product
                elif user_m == 3:
                    product_find = input("Enter product name to update: ").lower()
                    if product_find in store_items:
                        product_price = int(input("Enter new price: "))
                        product_quantity = int(input("Enter new quantity: "))
                        store_items[product_find] = {
                            "price": product_price,
                            "quantity": product_quantity
                        }
                        print(f"✅ {product_find} updated successfully!")
                    else:
                        print("❌ No product found in store.")

                # Search Product
                elif user_m == 4:
                    product_find = input("Enter product name to search: ").lower()
                    if product_find in store_items:
                        p = store_items[product_find]
                        print(f"🔍 {product_find.title()} — Price: {p['price']} | Quantity: {p['quantity']}")
                    else:
                        print("❌ No product found in store.")

                elif user_m == 5:
                    print("↩️ Returning to main menu...")

                elif user_m == 6:
                    print("thanks for comings, Good Bye")
                    break

                else:
                    print("⚠️ Invalid choice! Try again.")

            # ---------------- SHOPPING MENU ----------------
            elif user == 2:
                print("\n🛒 Welcome to Shopping!")
                print("Available Products:")
                for name, info in store_items.items():
                    print(f"{name.title()} — Price: {info['price']} | Quantity: {info['quantity']}")

                buy_prod = input("\nEnter product to buy: ").lower()
                if buy_prod in store_items:
                    buy_quantity = int(input("Enter quantity to buy: "))
                    available_qty = store_items[buy_prod]["quantity"]

                    if buy_quantity <= available_qty:
                        total_price = buy_quantity * store_items[buy_prod]["price"]
                        store_items[buy_prod]["quantity"] -= buy_quantity
                        print(f"\n✅ You bought {buy_quantity} x {buy_prod.title()} for Rs.{total_price}")
                        print(f"🧾 Remaining {buy_prod.title()} in stock: {store_items[buy_prod]['quantity']}")
                    else:
                        print("⚠️ Not enough stock available!")
                else:
                    print("❌ Product not found!")

            # ---------------- EXIT ----------------
            elif user == 3:
                print("\n👋 Thanks for coming, Goodbye!")
                break

            else:
                print("⚠️ Invalid number, please try again.")

        except ValueError:
            print("❌ Invalid input! Please enter only numbers.")


# Run the program
grocerystore()
