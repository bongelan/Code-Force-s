t=int(input())
for i in range(t):
    n=int(input())
    lst=list(map(int,input().split()))
    ans=0
    for i in range(n):
        for j in range(i+1,n):
            if (lst[j]-lst[i]) in lst[:j]:
                ans+=1
                break
    print(ans)