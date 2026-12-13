t= int(input())
for i in range(t):
    n = int(input())
    m= list(map(int,input().split()))
    l=0
    r=n-1
    ans=[]
    while l<=r:
        ans.append(m[l])
        l+=1
        ans.append(m[r])
        r-=1
    if n%2!=0:
        ans.pop()
        print(*ans)
    else:
        print(*ans)


