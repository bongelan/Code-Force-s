t = int(input())

for i in range(t):
    w,h,n = map(int , input().split())
    
    if w%2==0 and h%2==0:
        if w*h>=n:
            print("YES")
        else:
            print("NO")
    if w%2!=0 and h%2!=0:
        if n==1:
            print("YES")
        else:
            print("NO")

    if h%2==0 and w%2!=0:
        if h%n==0:
            print("YES")
        else:
            print("NO")
    if w%2==0 and h%2!=0:
        if w%n==0:
            print("YES")
        else:
            print("NO")
        
    
