from food_item import fooditem
from menu import Menu
from order import order
from resturant import resturent
from user import customer,admin,employe

def customers_menu():
    name = input("Enter Your name: ")
    gmail = input("Enter Your Gmail: ")
    address = input("Enter Your address: ")
    phone = input("Enter Your phone: ")
    Customer = customer(name=name,email=gmail,address=address,phone=phone)
    mamar_resturant = resturent("mamar resturant")
    while True:
        print(f'Welcom {Customer.name}!!')
        print("1.view menu")
        print("2.add item to cart")
        print("3.view cart")
        print("4.paybill")
        print("5.exit")
        choice = int(input("Enter Your Choice(1-5) : "))
        if choice == 1:
            Customer.view_fooditem(mamar_resturant)
        elif choice == 2 :
            item_name = input("Enter Your item Name : ")
            item_q = int(input("Enter Your item quantity : "))
            Customer.add_to_crat(mamar_resturant,item_name,item_q)
        elif choice == 3:
            Customer.show_crat()
        elif choice == 4:
            Customer.paybill()
        else:
            print("invalid input")
def Admin_menu():
    name = input("Enter Your name: ")

    gmail = input("Enter Your Gmail: ")
    address = input("Enter Your address: ")
    phone = input("Enter Your phone: ")
    Admin = admin(name=name,email=gmail,address=address,phone=phone)
    mamar_resturant = resturent("mamar resturant")
    while True:
        print(f'Welcome {Admin.name}!!')

        print("1.add item")
        print("2.add new employee")
        print("3.view employee")
        print("4.view item")

        print("5.delete item")
        print("6.exit")
        choice = int(input("Enter Your Choice(1-6) : "))
        if choice == 1:
            ltem_name_item = input("Enter item name: ")
            item_price  = int(input("Enter item price: "))
            item_quantity = int(input("Enter item quantity: "))
            item = fooditem(ltem_name_item,item_price,item_quantity)
            Admin.add_item(mamar_resturant,item)

        elif choice == 2:
           name = input("Enter Employee Name: ")
           email = input("Enter Employee Email: ")
           address = input("Enter Employee Address: ")
           phone = input("Enter Employee phone: ")
           age = int(input("Enter Employee age: "))
           designation = input("Enter Employee designation: ")
           salary = int(input("Enter Employee salary: "))
           emp = employe(name,email,address,phone,age,designation,salary)
           Admin.add_employe(mamar_resturant,emp)

        elif choice == 3:
            Admin.view_employes(mamar_resturant)
        elif choice == 4:
            Admin.view_item(mamar_resturant)
        elif choice == 5:
            item_name = input("Enter item name: ")
            Admin.remove_item(mamar_resturant,item_name)
        elif choice == 6:
            break
        else:
            print("invalid input")
while True:
    print("welcome Sir")
    print("1.customer")
    print("2.admin")
    print("3.exit")
    choice = int(input("Enter your choice(1-3): "))
    if choice == 1:
        customers_menu()
    elif choice == 2:
        Admin_menu()

    elif choice == 3:
        break
    else:
        print("invalid input")