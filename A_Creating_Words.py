n= int(input())
for i in range(n):
    
    a,b = map(str,input().split())
    v=a[0]+b[1:]

    c=b[0]+a[1:]
    print(c,v)
