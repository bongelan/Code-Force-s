n = int(input())
m= list(map(int,input().split()))
v=sorted(m)
l=[]
for i in range(n):
    l.append(m.index(v[i]))
for i in range(n):
    l[i]+=1
print(*l)

    
