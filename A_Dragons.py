s, n = map(int, input().split())

l = []

for _ in range(n):
    x, y = map(int, input().split())
    l.append((x, y))

l.sort()

for x, y in l:
    if s > x:
        s += y
    else:
        print("NO")
        break
else:
    print("YES")