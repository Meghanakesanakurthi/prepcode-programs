'''wap to create a dict to store the information'''
d={}
n=int(input())
for _ in range(n):
    d["Name"]=input("Enter your name:")
    d["Age"]=int(input("Enter your age"))
    d["Branch"]=input("Enter your Branch")
    print(d)