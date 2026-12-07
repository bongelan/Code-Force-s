n = int(input())
m=list(map(int,input().split()))
m.sort()
if len(m)%2!=0:
    v=len(m)//2
    print(m[v])
else:
    if len(m)%2==0:
        b=len(m)//2
        print(m[b-1])