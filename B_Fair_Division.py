t = int(input())

for i in range(t):
    n = int(input())
    m = list(map(int, input().split()))

    b = m.count(1)
    c = m.count(2)

    total = b + 2 * c

    if total % 2 != 0:
        print("NO")
    else:
        half = total // 2

        if half % 2 == 0 or b > 0:
            print("YES")
        else:
            print("NO")