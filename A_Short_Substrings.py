t=int(input())
for i in range(t):
    s=input()
    b=[]
    
    for i in range(len(s)):
        if i%2==0:
            b.append(s[i])
    ans=b.append(s[-1])
    print("".join(b))
