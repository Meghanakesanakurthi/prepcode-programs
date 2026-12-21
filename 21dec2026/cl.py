class Student:
    def __init__(self,name,marks):
        self.name=name
        if marks>=0 and marks<=100:
            self.marks=marks
            print(self.name,self.marks)
class Csm(Student):
    def display(self):
        return self.name,self.marks
s1=Csm("meghana",95)
s2=Csm("mahi",96)
s1.display()
s2.display()