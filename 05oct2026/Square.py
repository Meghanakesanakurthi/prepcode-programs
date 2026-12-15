#square
n = int(input())

for row in range(n):
    for col in range(n):
        if row == 0 or row == n - 1:
            print("*", end=" ")
        elif col == 0 or col == n - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()