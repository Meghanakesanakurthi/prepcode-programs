'''wap to find the max element in a list'''
l = []
n=int(input("enter a :"))
for i in range(n):
    a = int(input("Enter a number: "))
    l.append(a)
greatest=-1
for i in range(0,n):
    if l[i]>greatest:
        greatest=l[i]
print(greatest)

'''another'''
l = []
n=int(input("enter a :"))
for i in range(n):
    a = int(input("Enter a number: "))
    l.append(a)
greatest =max(l)
print(greatest)


