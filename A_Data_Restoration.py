
n = int(input())
a = list(map(int, input().split()))

b = sorted(a)

if a == b:
    print(0)
else:
    l = 0
    r = n - 1

    while a[l] == b[l]:
        l += 1

    while a[r] == b[r]:
        r -= 1

    a[l:r+1] = a[l:r+1][::-1]

    if a == b:
        print(l+1, r+1)
    else:
        print(-1)
