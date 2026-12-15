'''wap to find the sum of values from a to n'''
a = int(input("Enter starting value (a): "))
n = int(input("Enter ending value (n): "))

sum= 0

for i in range(a, n + 1):
    sum += i

print("Sum =", sum)