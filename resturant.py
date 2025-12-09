from menu import Menu
class resturent:
    def __init__(self,name):
        self.name = name
        self.employes = []
        self.menu = Menu()
    def add_employe(self,employee):
        self.employes.append(employee)
        print(f'{employee.name} is added!')
    def view_employe(self):
        for emp in self.employes:
            print(emp.name,emp.email,emp.address,emp.phone)
        