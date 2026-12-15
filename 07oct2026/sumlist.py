'''wap to store list of value to find the sum of total values'''
list = [10, 20, 30, 40]

sum = 0

for i in range(len(list)):
    sum = sum + list[i]

print(sum)

'''list'''
l=[]
n=int(input())
for i in range(0,n):
    a=int(input("enter a"))
    l.append(a)
sum=0
for val in l:
    sum=sum+val
print(sum)


'''list'''
l=[]
n=int(input())
for i in range(0,n):
    a=int(input("enter a"))
    l.append(a)
ans=sum(l)
print(ans)


