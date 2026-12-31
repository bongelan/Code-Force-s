t=int(input())
for _ in range(t):
    n=int(input())
    lst=list(map(int, input().split()))
    ans=0
    for i in range(n):
        for j in range(i):
            if lst[i] - lst[j] in lst[:i]:
                ans += 1
                break
    print(ans)