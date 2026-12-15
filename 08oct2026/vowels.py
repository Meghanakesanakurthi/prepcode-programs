name = input("Enter a name: ")
vowels = []
for ch in name:
    if ch in "aeiouAEIOU" and ch not in vowels:
        vowels.append(ch)

print(vowels)