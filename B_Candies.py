t= int(input())
for i in range(t):
    n= int(input())
    if n%2==0:
        print(-1)
        continue
    l=[]

    while n>1:
        if n%4==1:
            l.append(2)
            n=(n+1)//2
        else:
            l.append(1)
            n=(n-1)//2
    for i in range(len(l)):
        if l[i]==2:
            l[i]-=1
        else:
            l[i]+=1
    l.reverse()
    print(len(l))
    print(*l)

    