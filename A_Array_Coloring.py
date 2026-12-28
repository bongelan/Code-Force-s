t=int(input())

for i in range(t):
    n=int(input())
    l=list(map(int, input().split()))
    odd=0
    for x in l:
        if x % 2 != 0:
            odd += 1
    if odd %2== 0:
        print("YES")
    else:
        print("NO")