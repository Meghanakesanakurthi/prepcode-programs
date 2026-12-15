
l = [1, 3, 2, 4, 100, 2, 200]

s = set()
s.update(l)          # Add all list elements; `update(1)` is invalid

l = sorted(list(s))
count = 1
length = 1

print(l)

for cur in range(1, len(l)):   # Start at index 1
    prev = cur - 1

    if l[prev] + 1 == l[cur]:
        count += 1
    else:
        count = 1

    length = max(count, length)

print(length)