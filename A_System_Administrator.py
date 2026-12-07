n = int(input())
m=0
x1=[]
y1=[]
x2=[]
y2=[]
for i in range(n):
    t,x,y = map(int, input().split())
    if t==1:
        x1.append(x)
        y1.append(y)
    else:
        x2.append(x)
        y2.append(y)
m1=sum(x1)
m2=sum(y1)
b1=sum(x2)
b2= sum(y2)

if m1>=m2:
    print("LIVE")
else:
    print('DEAD')
if b1>=b2:
    print("LIVE")
else:
    print("DEAD")


    