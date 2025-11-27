# 🏗️ Project Structure (Fracture)
# 1️⃣ Main Menu
# Display all available options
# Add item
# View all items
# Update item
# Delete item
# Search item
# Billing system (optional for medium level)
# Exit
# 2️⃣ Data Structure
# Use a dictionary to store items
# Example structure:
# store = {
#     "apple": {"price": 100, "qty": 50},
#     "banana": {"price": 60, "qty": 30}
# }
# Each item has:
# Name
# Price
# # Quantity


def grocerystore():
    store_items = {"apple": {"price": 100, "quantity": 50},
                  "banana": {"price": 80, "quantity": 150}, }
    print("press 1 for CURD operation \nPress 2 for Shopping \nPress 3 for Exits")
    
    
    
    while True:
        user = int(input("Enter your number: "))
        try:
         if user ==1:
            print("Main menu \nDisplay all available options \nPress 1 add items \nPress 2 for View all items \nPress 3 for Update item \nPress 4 for Find Products \nPress 5 for Exits")
            user_m = int("Enter your Number: ")
            if user_m == 1:
                product = input("enter your Products").lower()
                if product in store_items:
                  print("Product already exists! Use 'Update Quantity' instead.")
                else:
                    product_price = int(input("enter your Product price")).lower()
                    product_quantity = int(input("enter your Product Quantity"))
                    store_items[product] = {"price": product_price, "quantity": product_quantity}
            elif user_m == 2:
                print(store_items) 
            elif user_m == 3:
                product_find = input("enter your product you want to update: ") 
                if product_find  in store_items:
                    product_price = int(input("enter your Product price")).lower()
                    product_quantity = int(input("enter your Product Quantity"))
                    store_items[product] = {"price": product_price, "quantity": product_quantity}
                    print(f"{product} is update and new price is {product_price} and new quantity is{product_quantity}")
                else:
                    print("No product fund in store ")
            elif user_m == 4:
                product_find = input("enter your product you want to update: ")   
                if product_find in store_items:
                    print(f"{product_find}")
                else:
                    print("No product in store")
            elif user_m == 5:
                print("Thanks for Coming, Go back to main menu")
            else:
                print("Try again you enter wrong Number")      


         elif user ==2:
            print(store_items)
            buy_prod = input("enter your product")
            if buy_prod in store_items:
                buy_quantity = int(input("enter your quantity"))
                store_items[product_quantity ]- buy_quantity 

                print(f"{product} and this price is {product_price} and quantity you buy is {buy_quantity}")


         elif user == 3:
            print("Thanks for coming, Good Bye")
            break
         else:
            print("You enter Wrong number, Try again") 
        except ValueError:
         print("❌ Invalid input! Please enter only numbers.") 
     



grocerystore()
