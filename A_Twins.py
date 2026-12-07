n = int(input())
m = list(map(int, input().split()))
m.sort()
sum=0
r=n-1
c=0
for i in range(n):
    sum+=m[i]
while True:
    if sum-m[r]>m[r]:
        c+=1
    else:
        if sum-m[r]<=m[r]:
            c=len(m)
print(c) 