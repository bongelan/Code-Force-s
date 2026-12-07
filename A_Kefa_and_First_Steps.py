n= int(input())
m=list(map(int,input().split()))
l=0
c=0
for i in range(n-1):
    if m[i]<=m[i+1]:
        l+=1
        c=max(l,c)
    else:
        l-=1
print(c+1)