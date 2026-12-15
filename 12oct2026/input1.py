#sum of squares of special elements  python program
l = [1,2,3,4]

n = len(l)
total = 0

for i in range(1, n + 1):
    if n % i == 0:        
        total += l[i - 1] ** 2

print(total)