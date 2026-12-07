n,m,a= map(int,input().split())
s=m//a
b=n//a
if m%a!=0 and n%2!=0:
    s+=1
    b+=1
    print(s*b)
elif n%2!=0 and m%2==0:
    b+=1
    print(s*b)
elif n%2==0 and m%2!=0:
    s+=1
    print(s*b)
elif n%2==0 and m%2==0:
    print(s*b)




