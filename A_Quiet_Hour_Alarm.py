t = int(input())

for _ in range(t):
    l = list(map(int, input().split()))
    a, d, L, R, k = l

    ans = a

    for j in range(k):
        if L <= ans <= R:
            ans = R + 1

        if j < k - 1:
            ans += d

    print(ans)