n = int(input())
l = list(map(int, input().split()))

maximum = max(l)
minimum = min(l)

max_index = l.index(maximum)
min_index = n - 1 - l[::-1].index(minimum)

total = max_index + (n - 1 - min_index)

if max_index > min_index:
    total -= 1

print(total)
