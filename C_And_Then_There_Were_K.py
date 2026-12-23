t = int(input())
for i in range(t):
    n = int(input())
    x= n-1
    while n&x!=0:
        n = n & x 
        x=x-1
    print(x)