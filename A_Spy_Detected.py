t= int(input())
dic={}
m=0
for i in range(t):
    n = int(input())
    l=list(map(int,input().split()))
    for  i in l:
        if i not in dic:
            dic[i]=1
        else:
            dic[i]+=1
    for i in dic:
        if dic[i]==1:
            m=i
    print(l.index(m)+1)

    


    


                        
                

    