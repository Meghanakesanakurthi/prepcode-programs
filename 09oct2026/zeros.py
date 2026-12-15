#move zeros to last in the list
l = []
n = int(input("Enter number of elements: "))

for i in range(n):
    a = int(input("Enter a number: "))
    l.append(a)

for i in l:
    if i == 0:
        l.remove(i)
        l.append(i)


print("List after moving zeros to last:", l)

#move zeros to last in the list
l=[5,0,6,2,3,0]
num=[]
zero=[]
for val in l:
    if val==0:
        zero.append(0)
    else:
        num.append(val)
num.extend(zero)
print(num)