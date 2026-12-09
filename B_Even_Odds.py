n,k = map(int,input().split())
l=[]
for i in range(n):
    l.append(i+1)
even=[]
odd=[]
for i in l:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
odd.extend(even)
print(odd[k-1])