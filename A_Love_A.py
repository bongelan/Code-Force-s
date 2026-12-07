s = input()

n = s.count('a')
l = len(s)

if n > l // 2:
    print(0)
else:
    print(l - 2 * n + 1)