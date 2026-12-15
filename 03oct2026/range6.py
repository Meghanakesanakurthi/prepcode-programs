'''wap to get your name as your input and find ascii val of every character to sum all the ascii values and print your name as odd num or even num'''
name = input("Enter your name: ")

total = 0

for char in name:
    ascii_value = ord(char)
    total += ascii_value

print("Sum of ASCII values =", total)

if total % 2 == 0:
    print(name, "is an Even name")
else:
    print(name, "is an Odd name")