'''wap to find the frequency of every character'''
s= input("Enter your Name: ")

freq = {}

for ch in s:
    if ch in freq:
        freq[ch] =freq[ch] +1
    else:
        freq[ch] = 1

for ch, count in freq.items():
    print(ch, ":", count)