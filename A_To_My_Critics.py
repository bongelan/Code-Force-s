n = int(input())
for i in range(n):
    a=list(map(int,input().split()))
    c=0
    m=0
    for i in range(len(a)-2):
        if a[i]+a[i+1]>=10 or a[i]+a[i+2]>=10:
            c+=1
        
    if c==0:
        print("NO")
    else:
        print("YES")
