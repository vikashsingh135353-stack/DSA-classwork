n=int(input("enter number"))
s=0
for i in range(1,n+1):
    r=n%10
    s=s+r
    n=n//10
print(s)
    
