t =int(input())
for i in range(t):
    n=int(input())
    l=list(map(int,input().split()))
    l.sort()
    left=0
    r=n-1
    m=0
    while left<r:
        a=abs(l[left]-l[r])
        m+=a
        left+=1
        r-=1
        a=0
    print(m)