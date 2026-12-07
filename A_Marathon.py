n = int(input())
for i in range(n):
    l=list(map(int,input().split()))
    c=0
    for i in range(len(l)):
        if l[0]<l[i]:
            c+=1
    print(c)
    