t = int(input())

for i in range(t):
    n = int(input())
    m = list(map(int, input().split()))
a=m.count(2)
b=m.count(1)
odd = b%2
if odd%2!=0:
    print("NO")
if odd%2==0:
    if odd==0:
        if a%2==0:
            print("YES")
        else:
               print("NO")
    else:
         print("YES")
