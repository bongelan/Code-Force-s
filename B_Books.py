n, t = map(int,input().split())
lst =list(map(int,input().split()))
total=0
l=0
ans=0

for i in range(n):
    total+=lst[i]
    

    while total >t:
        total -= lst[l]
        l+=1
    ans=max(ans,i-l+1)


print(ans)
