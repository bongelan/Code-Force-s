n = int(input())
for i in range(n):
    s,a,b,c = map(int,input().split())
    m=s//c
    t=m//a
    free=t*b
    ans=s+free
    print(ans)