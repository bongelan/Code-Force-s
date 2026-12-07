n= int(input())
for i in range(n):
    m = int(input())
    a= list(map(int,input().split()))
    l=[]
    for  i in range(m):
        for  j in range(1,m):
            if abs(a[i]-a[j])==1 or a[i]//2==a[j]//2:
                l.append(a[i])
                l.append(a[j])
        

    for i in a :
        if i  not in l:
            print("no")
    else:
        print("yes")