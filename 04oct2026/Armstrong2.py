n = input()

total = 0
power = len(n)

for i in n:
    value = int(i) ** power
    print(value)
    total = total + value

print("Sum =", total)

if total == int(n):
    print("Armstrong")
else:
    print("Not Armstrong")