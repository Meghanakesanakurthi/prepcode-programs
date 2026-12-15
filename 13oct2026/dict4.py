#wap to create a dict to store the information (dict inside dict)
d={}
for _ in range(3):
    d2={}
    Name =input("Enter your name:")
    Age =int(input("Enter your age"))
    Branch=input("Enter your Branch")
    d2["Name"]=Name
    d2["Age"]=Age
    d2["Branch"]=Branch
    d[Name]=d2
print(d)