n = int(input())
a = list(map(int, input().split()))

ans = 0

for x in set(a):
    for y in set(a):
        if x == y:
            continue

        count = 0
        best = 0

        for v in a:
            if v == y:
                continue
            if v == x:
                count += 1
                best = max(best, count)
            else:
                count = 0

        ans = max(ans, best)

print(ans)
