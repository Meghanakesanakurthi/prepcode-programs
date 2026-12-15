n = int(input())

for row in range(0,n):
    for col in range(0,n):
        if (row == 0 or row == n - 1 or col == 0 or
            (row == n // 2 and col >= n // 2) or
            (col == n - 1 and row >= n // 2)):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()