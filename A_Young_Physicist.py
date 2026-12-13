n = int(input())
x=list(map(int,input().split()))
y=list(map(int,input().split()))
z=list(map(int,input().split()))
c=-2
for i in range(n):
    if x[i]+z[i]+y[i]==0:
        c+=1
if c==1:
    print("YES")
else:
    print("NO")