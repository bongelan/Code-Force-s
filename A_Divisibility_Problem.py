n = int(input())
for i in range(n):

    a,b = map(int,input().split())
    c=0
    while a%b!=0:
        if a%b==0:
            print(0)
        else:
            c+=1
            a+=1
    print(c)
