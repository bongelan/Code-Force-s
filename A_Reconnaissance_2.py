n= int(input())
l=[]
m = list(map(int,input().split()))
for i in range(n-1):
    l.append(abs(m[i]-m[i+1]))
l.append(abs(m[0]-m[-1]))
ans=min(l)
for i in range(n-1):
    if abs(m[0]-m[-1])==ans:
        print(1,n)
        break
    else:
        if abs(m[i]-m[i+1])!=ans:
            continue
        else:
            print(i+1,i+2)
            break