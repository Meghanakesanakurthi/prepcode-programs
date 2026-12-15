#1
a = "*"
b = " "
n=int(input())
for i in range(n,0,-1):
    print(b*(n-i),a*i)
    
#2
for i in range(1,6):
    print(" "*(i-1)+"*"*(6-i))