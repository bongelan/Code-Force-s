t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    s = input()

    m = 0
    awake = -1

    for i in range(n):
        if s[i] == '1':
            awake = max(awake, i + k)

        elif i > awake:
            m += 1

    print(m)