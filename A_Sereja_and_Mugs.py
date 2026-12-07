n, m = map(int, input().split())
v = list(map(int, input().split()))
v.sort()
c=sum(v[:-1])
if c<=m:
    print("YES")
else:
    print("NO")


