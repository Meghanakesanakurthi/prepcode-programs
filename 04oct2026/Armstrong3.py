a=input()
n=len(a)
sum=0
for var in a:
    sum= sum+int(var)**n
a=int(a)
if (a==sum):
    print("Armstrong")
else:
    print("not Armstrong")

