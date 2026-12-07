n, t = map(int,input().split())

even=[]
odd=[]
for i in range(1,n+1):
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
odd.extend(even)

print(odd[t-1])

