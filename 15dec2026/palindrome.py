#palindrome
def reverse(n,rev=0):
    if n==0:
        return rev
    return reverse(n//10,rev*10 + n%10)
num=int(input("enter a num:"))
if num>=0 and num==reverse(num):
    print("palindrome")
else:
    print("not palindrome")