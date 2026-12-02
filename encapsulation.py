
class Employee():
    def __init__(self):
        self.__salary=500000
    def show_salary(self):
        return self.__salary
    def update_salary(self,amount):
        if amount>0:
            self.__salary=amount
            self.show_salary
        else:
            print("your salary is invalid")
emp=Employee()            
print(emp.show_salary())
emp.update_salary(500000)
print(emp.show_salary())

'''
class bankaccount():
    def __init__(self):
        self.balance=1000
    def _show_balance(self):
        print(f"Balance: ₹{self.balance}")
    def __update_balance(self, amount):
        self.balance +=amount
    def deposit(self,amount):
        if amount>0:
            self.__update_balance(amount)
            self._show_balance()
        else:
            print("your deposit is invalid")
    def withdraw(self,amount):
        if amount>0:
            self.__update_balance(-amount)
            self._show_balance()
        else:
            print("your deposit is invalid")
account=bankaccount()
account._show_balance()
account.deposit(500)
   '''     
'''
class Employee:
    def __init__(self, name, salary):
        self.name = name          # public attribute
        self.__salary = salary    # private attribute

emp = Employee("Fedrick",50000)
print(emp.name)       
print(emp.__salary)
'''
