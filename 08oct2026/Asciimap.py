name = input("Enter a name: ")

unique = []

for ch in name:
    if ch not in unique:
        unique.append(ch)

total = sum(map(ord, unique))

print("Unique characters =", unique)
print("ASCII value sum =", total)