n = int(input())
m = list(map(int,input().split()))
k=m[::-1]
l=[]
for i in k:
    if i not in l:
        l.append(i)
b=l[::-1]

print(len(l))
for i in range(len(b)):
    print(b[i],end=" ")

