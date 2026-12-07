
t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    s = a[0]
    ans = max(a)

    for i in range(1, n):
        x = a[i]

        s = x + 2 * s
        ans = max(ans, s)

    print(ans)
