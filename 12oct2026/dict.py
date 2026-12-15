'''dresses = ["red", "blue", "red", "blue"]

color = input("Enter color: ")

print(dresses.count(color))'''

dresses = ["red", "blue", "red", "blue"]

color = input("Enter color: ")
count = 0

for x in dresses:
    if x == color:
        count = count + 1

print(count)