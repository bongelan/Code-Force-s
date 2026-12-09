from collections import Counter

n,m = map(int,input().split())
arr = []
for _ in range(m):
    x,y = map(str, input().split())
    v= int(y)
    arr.append({v : x})

x = []
for i in range(m):
    x.append(arr[i].get())
print(x)
y = Counter(x)

print(x)


