t= int (input())
for i in range(t):
    l = list(map(int,input().split()))
    dic={}
    for  i in l:
        if i not in dic:
            dic[i]=1
        else:
            dic[i]+=1
    for i in dic:
        if dic[i]==1:
            print(i)

    
