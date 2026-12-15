'''find the sum of 2nd index to nth index'''
l = []
n = int(input("Enter number of elements: "))
for i in range(n):
    a = int(input("Enter a number: "))
    l.append(a)
total = sum(l[1:])
print("Sum =", total)
