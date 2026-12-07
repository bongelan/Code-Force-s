
from bisect import bisect_right

n = int(input())
a = list(map(int, input().split()))

a.sort()

q = int(input())
c=0

for _ in range(q):
    m = int(input())
    print(bisect_right(a,m))

