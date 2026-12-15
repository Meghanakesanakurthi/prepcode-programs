name = input("Enter a name: ")

unique = []

for ch in name:
    if ch not in unique:
        unique.append(ch)

total = 0

for ch in unique:
    total = total + ord(ch)

print("Unique characters =", unique)
print("ASCII value sum =", total)