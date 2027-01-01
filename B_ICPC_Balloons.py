t=int(input())
for i in range(t):
    n= int(input())
    s=input()
    c=0
    dic={}
    for i in s:
        if i not in dic:
            c+=2
            dic[i]=1
        else:
            dic[i]+=1
            c+=1
    print(c)