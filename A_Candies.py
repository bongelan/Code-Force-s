n, m = map(int, input().split())

l = []
b = n // m
v = n % m

for i in range(m):
    l.append(b)

for i in range(v, 0, -1):
    l[m-i] += 1

print(*l)