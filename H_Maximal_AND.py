
t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    ans = 0

    for bit in range(30, -1, -1):
        cost = 0

        for x in a:
            if not (x & (1 << bit)):
                cost += 1

        if cost <= k:
            ans |= (1 << bit)
            k -= cost

    print(ans)
