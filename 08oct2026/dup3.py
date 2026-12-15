l=list()
n=int(input())
for i in range(n):
    l.append(int(input()))
ans=[]
for val in l:
    if l.count(val)==1 and val not in ans:
        ans.append(val)
print(ans)