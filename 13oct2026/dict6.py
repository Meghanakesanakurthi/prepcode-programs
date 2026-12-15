'''wap to find the frequency of every character index'''
text = input("Enter a string: ")

char = {}

for index, ch in enumerate(text):
    if ch in char:
        char[ch].append(index)
    else:
        char[ch] = [index]

for ch, indexes in char.items():
    print(ch, ":", indexes)