n, k = map(int,input().split())
m = 10*n
for i in range(n+1,m):
    if i%k==0:
        print(i)
        break