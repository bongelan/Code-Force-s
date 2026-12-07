n,m = map(int,input().split())
l=list(map(int,input().split()))
l.sort()
ans=0
for i in range(m):
    if l[i]<0:
        ans+=l[i]
print(abs(ans))

