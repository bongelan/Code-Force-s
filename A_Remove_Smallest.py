n = int(input())
for i in range(n):
    m= int(input())
    v=list(map(int,input().split()))
    v.sort()
    c=0
    for i in range(m-1):
        if abs(v[i]-v[i+1])<=1:
            c+=1
    if c==m-1:
        print("YES")
    else:
        print("NO")
            
