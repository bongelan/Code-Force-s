t= int(input())
for i in range(t):
    n=input()
    l=[]
    for i in range(len(n)//2):
        l.append(n[i])
    ans="".join(l)
    if ans *2== n:
        print("YES")
    elif len(set(n))==1:
        if len(n)%2==0:
            print("YES")
        else:
            print("NO")
    else:
        print("NO")


t= int(input())
for i in range(t):
    n=input()
    l=[]
    for i in range(len(n)//2):
        l.append(n[i])
    ans="".join(l)
    if ans *2== n:
        print("YES")
    elif len(set(n))==1:
        if len(n)%2==0:
            print("YES")
        else:
            print("NO")
    else:
        print("NO")


