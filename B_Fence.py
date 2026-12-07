n, k = map(int, input().split())
l = list(map(int, input().split()))

total = sum(l[:k])
mn = total
ans = 1

for i in range(k, n):
    total = total - l[i-k] + l[i]

    if total < mn:
        mn = total
        ans = i-k+2

print(ans)