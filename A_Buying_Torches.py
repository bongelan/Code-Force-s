
t = int(input())

for _ in range(t):
    k, n, x = map(int, input().split())

    sticks = x * (n + 1) - 1

    trades = (sticks + k - 2) // (k - 1)

    print(trades + x)
