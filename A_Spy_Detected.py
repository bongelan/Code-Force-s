t= int(input())
for i in range(t):
    n = int(input())
    l=list(map(int,input().split()))
    ls=sorted(l)
    m=ls[0]
    
    v=ls[-1]
    ans1=l.count(m)
    ans2=l.count(v)
    if ans1==1:
        print((l.index(m))+1)
    else:
        print((l.index(v))+1)


    


                        
                

    