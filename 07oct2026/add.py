''' list'''
l=list()
n=int(input())
for i in range(0,n):
    l.append(0)
    a=int(input("enter a:"))
    l[i]=a
print(l)

''' insert'''
l=[1,2,3,4,5]
l.insert(2,100)
print(l)

'''extend'''
l=[1,2,3,4,5]
a=[2,4,6]
l.extend(a)
print(l)