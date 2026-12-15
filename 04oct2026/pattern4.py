#2 even
n = int(input("Enter number: "))

for i in range(n):
    print(" " * (n - i - 1), end="")
    print("* " * (i + 1))

#3 odd 
n = int(input())

for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))

    
n = int(input())

for row in range(1, n + 1):
    for col in range(1, 2 * n):
        if col >= n - row + 1 and col <= n + row - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()
