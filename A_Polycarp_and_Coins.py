t=int(input())
for i in range(t):
    n=int(input())
    x=n//3
    y=x+1
    if n%3==0:
        y=x
        print(x,y)
    else:
        print(y,x)
    