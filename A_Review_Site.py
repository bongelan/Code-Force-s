t= int(input())
for i in range(t):
    n = int(input())
    l=list(map(int,input().split()))
    
    dic={}
    if n==1 or n==2:
        print(0)
    if n==3:
        print(2)
        
    if n>3:
        for i in l:
            if i not in dic:
                dic[i]=1
            else:
                dic[i]+=1
        mx=max(dic.values())
        print(mx)
        
    