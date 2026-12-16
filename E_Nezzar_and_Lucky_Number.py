t= int(input())
c=[]
for i in range(t):
    q,d = map(int,input().split())
    l=list(map(int,input().split()))
    for i in l:
        if i>d*10:
            c.append("YES")
        
        while str(d) not in str(i):
            i-=d
            if i<0:
                break
        if str(d) in str(i):
            print("YES")
        else:
            print("NO")
            
        

        

