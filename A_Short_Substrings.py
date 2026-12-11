t = int(input())
for i in range(t):
    s= input()
    l=[]
    m=[]
    for i in range((len(s))):
        l.append(s[i])
        
    for i in range(len(l)):
        if i%2!=0:
            m.append(l[i])
        else:
            if i==0:
                m.append(l[i])
            else:
                continue
    print("".join(m))


