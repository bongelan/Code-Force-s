n ,d=map(int,input().split())
l=list(map(int,input().split()))
l.sort()
sum=0
v=[]
m=0
for i in range(len(l)):
    sum+=l[i]
    m+=sum
    if sum>d:
        v.append(sum)
        sum=0
    else:
        continue
print(len(v))


