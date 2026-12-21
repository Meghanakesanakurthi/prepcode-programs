#Student Grades

class Student: 
    def __init__(self,name,rollno,marks):
        self.name=name
        self.rollno=rollno
        self.marks=marks
    def csm(self):
        print("name:",self.name)
        print("rollno:",self.rollno)
        print("marks:",self.marks)
    def marks(self,marks):
        if marks>=0 and marks<=100:
            self.marks= marks
        else:
            print("Fail")
s1=Student("Meghana",21,76)
s2=Student("Mahi",6,100)
s1.csm()
s2.csm()
