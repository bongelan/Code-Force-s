t = int(input())

for _ in range(t):
    x, n = map(int, input().split())
    ans = 1
    for i in range(1,int(x ** 0.5)+1):
        if x % i == 0:
            if x // i >= n:
                ans = max(ans,i)
            if i >= n:
                ans = max(ans,x // i)
    print(ans)

