n, x = map(int, input().split())
count =0
for i in range(1,n+1):
    if i>x:
        break
    if x%i==0:
        count +=1
print(count)