n = int(input())
for i in range(n):
    m= int(input())
    x = list(map(int,input().split()))
    x.sort()
    c=0
  
    for i in range(1,len(x)):
        if x[i]==x[i-1]:
            c+=1
    if c!=0:
        print('NO')
    else:
        print("YES")
           

