class Rectangle:
    
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def display(self):
        return self.length*self.breadth
r1 = Rectangle(10,5)
print("Area of rectangle ",r1.display())
