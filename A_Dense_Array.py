t= int(input())
for i in range(t):
    n= int(input())
    m= list(map(int,input().split()))
    c=0
    for i in range(n-1):
        mx=max(m[i],m[i+1])
        mn=min(m[i],m[i+1])
        while mx>2*mn:
            c+=1
            mn=2*mn
    print(c)

