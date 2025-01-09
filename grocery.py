def add_item(cart):
    item=input("Enter item name:")
    price=float(input(f"Enter price of{item}:rs"))
    quantity=int(input(f"Enter quantity of {item}:"))
    Cart.append((item,price,quantity))
def display_bill(cart):
    print("\n______ your Bill_____")
    total=0
    for item,price,quantity in cart:
        total+=price*quantity
        print(f"{item}*{quantity}=rs{price*quantity:,2f}")
        print(f"total bill:rs float:,2f")
def grocery_store():
    cart=[]
    while True:
        choice=input("1. add item2.view bill 3.exit:")
        if choice=="1":
            add_item(cart)
        elif choice=='2':
            display_bill(cart)
        elif choice=='3':
            print("thank you for shopping!")
            break
        else:
            print("Invalid choice")
grocery_store()
      





    