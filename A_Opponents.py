n,m = map(int,input().split())
l=[]
for i in range(m):
    s=input()
    l.append(s)
c=0
v=0
for i in l:
    if "0" in i:
        c+=1
        v=max(v,c)
    else:
        c=0
print(v)

    
