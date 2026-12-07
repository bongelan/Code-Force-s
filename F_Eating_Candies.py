t = int(input())

for i in range(t):
    n = int(input())
    m = list(map(int, input().split()))

    l = 0
    r = n - 1
    aw = 0
    bw = 0
    ans = 0

    while l <= r:
        if aw <= bw:
            aw += m[l]
            l += 1
        else:
            bw += m[r]
            r -= 1

        if aw == bw:
            ans = max(ans, l + (n - 1 - r))

    print(ans)