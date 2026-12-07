n, k = map(int , input().split())
m=str(n)
for i in range(k):
    if m[-1]!='0':
        n-=1
        m=str(n)
    else:
        n=n//10
        m=str(n)
print(n)

    