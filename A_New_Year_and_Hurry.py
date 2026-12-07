n,k = map(int,input().split())
m=0
l=[]
timeleft=240
diff=timeleft-k
total=0
c=0
for i in range(1,n+1):
    m=5*i
    l.append(m)
for i in range(len(l)):
    total+=l[i]
    if total<=diff:
        c+=1
print(c)
