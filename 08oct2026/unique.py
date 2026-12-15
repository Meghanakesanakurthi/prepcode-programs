l = []
name = input("Enter a name: ")
for i in name:
    l.append(i)
unique = []
for val in l:
    if l.count(val) == 1 and val not in unique:
        unique.append(val)
print(unique)