s=input()
n =input()
l=[]
for i in range(len(s)):
    if s[i]!=n[i]:
        l.append(1)
    else:
        l.append(0)
        
for i in range(len(l)):
    print(l[i],end="")