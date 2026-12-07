t = int(input())
for i in range(t):
    n = int(input())
    m = list(map(int , input().split()))
    l=[]
    odd=[]
    if n==1:
        print("YES")
    for i in range(n):
        if m[i]%2==0:
            l.append(m[i])
        else:
            if m[i]==1:
                continue
            else:

                odd.append(m[i])

    if len(l)==n :
        print("YES")
    elif len(odd)==n:
        print("YES")
    elif len(l)==len(odd):
        print("YES")
    elif len(l)!=len(odd):
        print("NO")
    else:
        print("NO")


