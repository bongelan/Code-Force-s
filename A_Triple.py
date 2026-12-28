t=int(input())
for i in range(t):
    c=0
    n = int(input())
    l=list(map(int,input().split()))
    l.sort()
    m=0
    ans= False
    for i in range(len(l)-1):
        if l[i]==l[i+1]:
            c+=1
            if c==2:
                m=l[i]
                ans=True
                break
        else:
            c=0
    if ans:
        print(m)
    else:
        print(-1)

            



