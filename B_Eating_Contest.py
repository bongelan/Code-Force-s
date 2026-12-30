t=int(input())
for i in range(t):
    m,n=map(int,input().split())
    x,y=map(int,input().split())
    if m==x or n==y or x==1 or y==1:
        print("Alice")
    elif (m*n)%2!=0:
        print("Bob")
    else:
        print("Alice")