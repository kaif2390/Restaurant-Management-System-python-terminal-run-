
from abc import ABC
from order import order
from food_item import fooditem
class user(ABC):
    def __init__(self,name,email,address,phone):
        self.name = name
        self.email = email
        self.address = address
        self.phone = phone
class customer(user):
    def __init__(self, name, email, address, phone):
        super().__init__(name, email, address, phone)
        self.cart = order()
    def view_fooditem(self,resturent):
        resturent.menu.show_menu()
    def add_to_crat(self,resturent,item,quantity):
        item = resturent.menu.find_item(item)
        if item:
            if quantity > item.quantity:
                print("quantity exceed")
            else:
                item.quantity = quantity
                self.cart.add_item(item)
        else:
            print('item not found')
    def show_crat(self):
        print("**crat list**")
        for item,quantity in self.cart.items.items():
            print(f"{item.name} {item.price} {item.quantity}")
        print(f"total price : {self.cart.total_price}")
    def paybill(self):
        print(f"{self.cart.total_price} paid successfully")
        self.cart.clear()


class employe(user):
    def __init__(self, name, email, address, phone,age,degination,salary):
        super().__init__(name, email, address, phone)
        self.age = age
        self.degination = degination
        self.salary = salary
class admin(user):
    def __init__(self, name, email, address, phone):
        super().__init__(name, email, address, phone)
       
    def add_employe(self,resturent,employee):
        resturent.add_employe(employee)
    def view_employes(self,resturent):
        resturent.view_employe()
    def add_item(self,resturent,item):
        resturent.menu.add_item(item)
    def remove_item(self,resturent,item):
        resturent.menu.remove_item(item)
    def view_item(self,resturant):
        resturant.menu.show_menu()


# ad = admin('saleh evna kaif','kaif@gmail.com','sherpur','01771448479')
# ad.add_employe('jamal','jamal@gmail.com','dhaka','018376353',23,'chef',12000)
# ad.view_employe()
# mamar_dokan = resturent('mamar_dokoan')
# ad = admin('saleh evna kaif','kaif@gmail.com','dhaka','01771448479')
# item = fooditem('pizza',12,100)
# item2 =  fooditem('singara',5,200)
# ad.add_item(mamar_dokan,item)
# ad.add_item(mamar_dokan,item2)
# customer1 = customer('rahim','raf@gmail.com','dhaka','017713374')
# customer1.view_fooditem(mamar_dokan)
# item = input("enter item name: ")
# item_q = int(input("enter item quantity: "))
# customer1.add_to_crat(mamar_dokan,item,item_q)
# customer1.show_crat()