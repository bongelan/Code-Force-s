t = int(input())
for i in range(t):
    x,y,z=map(int,input().split())
    mx= max(x,y,z)
    mn= min(x,y,z)
    l=[]
    l.append(mx)
    l.append(mn)
    l.append(mn)
    x1=max(l[0],l[1])
    y1=max(l[0],l[-1])
    z1=max(l[1],l[2])
    if x1==x and y==y1 and z==z1:
        print("YES")
        print(l)
    elif l[-1]!=0:
            l[-1]-=1
            if x1==x and y==y1 and z==z1:
                    print("YES")
                    print(l)
    else:
        print("NO")



