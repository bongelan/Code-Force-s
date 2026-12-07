n = int(input())
for i in range(n):
    m = int(input())
    v= map(int,input().split())
    b= sorted(v)
    c=float("inf")
    for i in range(m-1):
        ans=b[i+1]-b[i]
        c=min(ans,c)
    print(c)