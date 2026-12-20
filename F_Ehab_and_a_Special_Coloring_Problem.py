
n = int(input())
l=[]
for i in range(n-1):
    if i%2==0:
        l.append(1)
    else:
        l.append(2)

print(*l)
