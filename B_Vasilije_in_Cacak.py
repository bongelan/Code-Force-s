t= int(input())
for i in range(t):
    n,k,x = map(int,input().split())
    m=x//n
    v=m+(m*k)
    if v <=x:
        print("YES")
    else:
        print("NO")

