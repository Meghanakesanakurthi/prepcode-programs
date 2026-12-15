n = int(input())

for row in range(0,n):
    for col in range(0,n):
        if col == n // 2 - row:
            print("*", end=" ")
        elif col==0 and row==0:
            print(" ",end=" ")
        elif col == n // 2 + row:
            print("*", end=" ")
        elif row == n // 2:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()