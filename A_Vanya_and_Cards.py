n, m =map(int,input().split())
a=list(map(int,input().split()))
sum=0
for i in range(m+1):
    sum+=i
b=0

for i in range(len(a)):
    b+=a[i]
print(sum-abs(b))