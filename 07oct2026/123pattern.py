#1
n = int(input("Enter number: "))

for row in range(1, n + 1):
    for col in range(1, 2 * n):
        if col >= n - row + 1 and col <= n + row - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()

#2
n = int(input("Enter number: "))

for row in range(1, n + 1):
    for col in range(1, 2 * n):
        if col < n - row + 1:
            print(" ", end="")
        elif col <= n + row - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()