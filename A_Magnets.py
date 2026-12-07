n = int(input())
c=1
l=[]
for i in range(n):
    s=int(input())
    l.append(s)
for i in range(len(l)-1):
    if l[i]!=l[i+1]:
        c+=1
print(c)
