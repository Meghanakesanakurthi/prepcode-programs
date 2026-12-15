''''n = int(input())

for row in range(0,n):
    for col in range(0,n):
        print("*", end=" ")
    print()'''

n=int(input())
for row in range(n):
    for col in range(n):
        if col == 0 or row == 0 or row == 6:
            print("*", end=" ")
        elif row == 3 and col >= 3:
            print("*", end=" ")
        elif col == 6 and row >= 3:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()