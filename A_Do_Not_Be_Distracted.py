t = int(input())
c=0
l=[]
for i in range(t):
    n = int(input())
    s = input()
    
    for i in s:
        l.append(i)
        if len(l)>n:
            continue
    print(l)
    