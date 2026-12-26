t=int(input())
l=[]
for i in range(t):
    n= int(input())
    l.append(n)
m=[]
for i in l:
    if i not in m:
        m.append(i)
    else:
        continue
print(len(m))

    
    