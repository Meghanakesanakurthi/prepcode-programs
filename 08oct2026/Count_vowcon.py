name = input("Enter a name: ")

vowels = []
consonants = []
v = "aeiouAEIOU"
for ch in name:
    if ch in v and ch not in vowels:
        vowels.append(ch)
    else:
        consonants.append(ch)
print("Vowels =", vowels)
print("Consonants =", consonants)
