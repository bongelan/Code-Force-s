n= int(input())
m=list(map(int,input().split()))
even=0
odd=0
for i in m:
    if i%2==0:
        even+=1
    else:
        odd+=1
if even==1:
    for i in range(n):
        if m[i]%2==0:
            print(i+1)
else:
    for i in range(n):
        if m[i]%2!=0:
            print(i+1)
