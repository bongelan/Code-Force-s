n = int(input())
a = list(map(int, input().split()))

arr = []
first = True
k = 0
for i in range(n):
    if first:
        curr = a[i]
        first = False
        k += 1
        pass

    prev = curr
    curr = a[i]
    if prev == curr:
        k += 1
    else:
        arr.append((curr, k))
        k = 1


print(arr)