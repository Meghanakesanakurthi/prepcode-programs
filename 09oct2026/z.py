#move zeros to last in the list
l=[5,0,6,2,3,0]
num=[]
zero=[]
for val in l:
    if val==0:
        zero.append(0)
    else:
        num.append(val)
num.extend(zero)
print(num)