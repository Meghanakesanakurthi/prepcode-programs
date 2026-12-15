#wap to get a integer value from user and find the 2nd max element in list
l = []
n = int(input("Enter number of elements: "))

for i in range(0, n):
    a = int(input("Enter a number: "))
    l.append(a)

l.sort()

print("Second maximum =", l[-2])
 
#wap to get a integer value from user and find the 2nd max element in list using count()


l = []
n = int(input("Enter number of elements: "))

for i in range(0, n):
    a = int(input("Enter a number: "))
    l.append(a)
l=sorted(l)
l=l[::-1]
c=l.count(max(l))
print(l[c])