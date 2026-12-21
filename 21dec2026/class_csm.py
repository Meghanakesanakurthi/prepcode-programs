#grades i

class Student: 
    def __init__(self,name,rollno,grade):
        self.name=name
        self.rollno=rollno
        self.grade=grade
    def csm(self):
        print("Name:",self.name)
        print("Rollno:",self.rollno)
        print("Grade:",self.grade)
s1=Student("Meghana",21,"A")
s2=Student("Mahi",6,"S")
s1.csm()
s2.csm()
