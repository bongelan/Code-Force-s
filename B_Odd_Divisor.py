t = int(input())
for i in range(t):
    n= int(input())
    for i in range(1,int(n**0.5)):
        k=i+2
        if n%k==0:
            print("YES")
        else:
            print("NO")