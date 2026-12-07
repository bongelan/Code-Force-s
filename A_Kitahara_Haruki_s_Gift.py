n = int(input())
w=list(map(int,input().split()))
odd = w.count(100)
l=w.count(200)

if odd%2!=0:
    print("NO")
if odd%2==0:
    if odd==0:
        if l%2==0:
            print("YES")
        else:
               print("NO")
    else:
         print("YES")

