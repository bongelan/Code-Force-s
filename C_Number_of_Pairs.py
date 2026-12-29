t=int(input())
for i in range(t):
    n,k,c=map(int,input().split())
    lst=list(map(int,input().split()))
    lst.sort()
    l=0
    r=n-1
    count=0
    ans=0
    while l<r:
        mid = l+r//2
        if lst[l]+lst[mid]>=k:
            ans+=1
            l=mid-1
        else:
            l+=1
    print(ans)   
