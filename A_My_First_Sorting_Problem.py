n=int(input())
for i in range(n):
    x,y= map(int,input().split())
    m=max(x,y)
    c=min(x,y)
    print(c,m)