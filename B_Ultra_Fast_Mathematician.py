n=input()
m=input()
s= str(n)
x=str(m)
l1=[]
l2=[]
ans=[]
for i in s:
    l1.append(i)
for i in x:
    l2.append(i)
for i in range(len(l1)):
    if l1[i]==l2[i]:
        ans.append(0)
    else:
        ans.append(1)
print(*ans,sep="")