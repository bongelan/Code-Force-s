n = int(input())
x=list(map(int,input().split()))
y=list(map(int,input().split()))
x1=x[1:]
y1=y[1:]
l1=[]
l2=[]
for i in x1 :
    if i not in l1:
        l1.append(i)
for i in y1 :
    if i not in l2:
        l2.append(i)
for i in l1:
    if i not in l2:
        l2.append(i)
if len(l2)==n:
    print("I become the guy.")
else:
    print("Oh, my keyboard!")