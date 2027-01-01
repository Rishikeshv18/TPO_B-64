# Cafe Billing Management System

# Product Dictionary
products = {
    1: {"name": "Coffee", "price": 50},
    2: {"name": "Tea", "price": 20},
    3: {"name": "Burger", "price": 100},
    4: {"name": "Pizza", "price": 150},
    5: {"name": "Sandwich", "price": 80},
    6: {"name": "Cold Drink", "price": 40}
}

# Cart Dictionary
cart = {}

# Order Dictionary
orders = {}

while True:

    print("\n========== WELCOME TO MUSAFIR CAFE ==========")
    print("1. Display Products")
    print("2. Add Product to Cart")
    print("3. View Cart")
    print("4. Generate Bill")
    print("5. View Orders")
    print("6. Exit")

    choice = int(input("\nEnter your choice: "))

    # Display Products
    if choice == 1:
        print("\n---------- MENU ----------")

        for key, value in products.items():
            print(key, value["name"], "- Rs.", value["price"])

    # Add Product to Cart
    elif choice == 2:

        product_id = int(input("Enter Product ID: "))

        if product_id in products:

            quantity = int(input("Enter Quantity: "))

            if quantity > 0:

                if product_id in cart:
                    cart[product_id]["quantity"] += quantity

                else:
                    cart[product_id] = {
                        "name": products[product_id]["name"],
                        "price": products[product_id]["price"],
                        "quantity": quantity
                    }

                print("Product added to cart successfully!")

            else:
                print("Invalid Quantity!")

        else:
            print("Product Not Found!")

    # View Cart
    elif choice == 3:

        if len(cart) == 0:
            print("Your Cart is Empty!")

        else:
            print("\n---------- YOUR CART ----------")

            total = 0

            for key, value in cart.items():

                amount = value["price"] * value["quantity"]
                total = total + amount

                print(value["name"], "x", value["quantity"], "=", amount)

            print("Total Amount: Rs.", total)

    # Generate Bill
    elif choice == 4:

        if len(cart) == 0:
            print("Cart is Empty! Add Products First.")

        else:

            total = 0

            print("\n========== FINAL BILL ==========")

            for key, value in cart.items():

                amount = value["price"] * value["quantity"]
                total = total + amount

                print(value["name"], "x", value["quantity"], "=", amount)

            print("--------------------------------")
            print("Total Bill: Rs.", total)

            order_id = len(orders) + 1

            orders[order_id] = {
                "items": cart.copy(),
                "total": total
            }

            print("Order ID:", order_id)
            print("Thank You! Visit Again.")

            cart.clear()

    # View Orders
    elif choice == 5:

        if len(orders) == 0:
            print("No Orders Available!")

        else:

            print("\n========== ORDER HISTORY ==========")

            for key, value in orders.items():

                print("\nOrder ID:", key)

                for item in value["items"].values():
                    print(item["name"], "x", item["quantity"])

                print("Total: Rs.", value["total"])

    # Exit
    elif choice == 6:
        print("Thank You for Visiting Our Cafe!")
        break

    else:
        print("Invalid Choice! Please Try Again.")