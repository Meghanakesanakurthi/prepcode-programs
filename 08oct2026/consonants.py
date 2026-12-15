name = input("Enter a name: ")

consonants = []

for ch in name:
    if ch not in "aeiouAEIOU" and ch not in consonants:
        consonants.append(ch)

print(consonants)