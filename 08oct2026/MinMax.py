'''sum of min element and max element'''
l = []
n = int(input("Enter number of elements: "))
for i in range(0,n):
    a = int(input("Enter a number: "))
    l.append(a)
smallest = min(l)
greatest = max(l)
print("Sum =", smallest + greatest)