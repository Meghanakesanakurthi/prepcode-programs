'''Wap to check the given number is perfect or not'''
r = int(input("Enter a number: "))

l = 1
sum = 0

while l < r:
    if r % l == 0:
        sum += l
    l += 1

if r > 0 and sum == r:
    print(r,"is a perfect number")
else:
    print(r, "is not a perfect number")