n = int(input())
m = list(map(int,input().split()))
sum=0
for i in range(len(m)):
    sum+=m[i]
c=len(m)+1
v=(c*(c+1))//2
print(v-sum)
