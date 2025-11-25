def add_item(cart):
    item=input("enter item name:")
    price=float(input(f"enter price of {item}:₹"))
    quantity=int(input(f"enter quantity of {item}:"))
    cart.append((item,price,quantity))
def display_bill(cart):
    print("\n----your bill----")
    total=0
    for item,price,quantity in cart:
        total += price*quantity
        print(f"{item}x{quantity}=₹{price*quantity:.2f}")
    print(f"total bill:₹{total:.2f}\n")
def grocery_store():
    cart=[]
    while True:
        choice = input("1.add item 2.view bill 3.exit:")
        if choice == "1":
            add_item(cart)
        elif choice == "2":
            display_bill(cart)
        elif choice == "3":
            print("thank you for shopping!")
            break
        else:
            print("invalid choice.:")
grocery_store()                            

