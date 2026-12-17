class Employee:
    def __init__(self,name,salary):
        self.name = name
        if salary>=0:
            self.salary = salary
            print(self.name,self.salary)
    def display(self):
        return self.name ,self.salary
E=Employee("meghana",2903033)
E.display()
