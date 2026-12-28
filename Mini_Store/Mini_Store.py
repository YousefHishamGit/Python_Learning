products = {
    "Laptop": 1000,
    "Mouse": 20,
    "Keyboard": 50,
    "Monitor": 300
}
cart = {}

def Show_Products():
    print("####### Show Product #######")
    for i , (item,price) in enumerate(products.items(),start=1):
        print(f"{i}. {item}    -${price}")


def Add_To_cart(key,qun):
    print("####### Add to Cart #######")
    if key not in products:
        print(f"Product '{key}' not found.")
        return
    if qun <= 0:
        print("Quantity must be greater than 0.")
        return
    price=products[key]
    cart[key] = cart.get(key, 0) + qun
    print(f"Added {qun} x {key} (${price} each)")
    



def View_Cart():
    print("####### View Cart #######")
    if not cart:
        print("Cart is empty.")
        return
    total=0
    for i, (item, qty) in enumerate(cart.items(), start=1):
        price=products[item]
        subtotal=price*qty
        total+=subtotal
        print(f"{i}. {item} x{qty} - ${price} each (Subtotal: ${subtotal})")
    print(f"Total: ${total}")

def remove_from_cart(key):
    print("####### Remove Product From Cart #######")
    if key not in cart:
        print(f"Product '{key}' not found in cart.")
        return
    del cart[key]
    print(f"Removed '{key}' from cart.")


def Checkout():
    print("####### CheckOut #######")
    if not cart:
        print("Cart is empty. Nothing to checkout.")
        return None
    print("=== Your Cart Now ===")
    View_Cart()
    choice = input("Confirm order? (y/n): ").strip().lower()
    if choice != "y":
            print("Checkout cancelled.")
            return None
    cart.clear()
    print("Order completed! Thank you for your purchase.")



def run():
    while True:
        print("\n=========== MINI STORE ===========")
        print("1. Show Products")
        print("2. Add Product to Cart")
        print("3. View Cart")
        print("4. Remove Product from Cart")
        print("5. Checkout")
        print("6. Exit")
        choice = input("\nChoose an option: ").strip()
        if choice == "1":
            Show_Products()
        elif choice=="2":
            key=input("Enter name of Product: ")
            qty=int(input("Enter quantity: " ))
            Add_To_cart(key,qty)
        elif choice=="3":
            View_Cart()
        elif choice=="4":
            key=input("Enter name of Product that you want to Delete: ")
            remove_from_cart(key)
        elif choice=="5":
            Checkout()
        else:
            print("Goodbye!")
            break


run()





