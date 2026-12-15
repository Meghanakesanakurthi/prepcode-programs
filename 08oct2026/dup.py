'''wap to print only duplicate elements in a list'''
l = []
duplicate = []

n = int(input("Enter number of elements: "))

for i in range(n):
    a = int(input("Enter a number: "))
    l.append(a)

for i in l:
    if i in duplicate:
        print(i)
    else:
        duplicate.append(i)