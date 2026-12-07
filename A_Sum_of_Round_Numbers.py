t = int(input())
for i in range(t):
    n =int(input())
    s=str(n)
    if len(s)==1:
        if s[0]!=0:
            print("YES")
    else:
        m=s.count('0')
        if len(s)-1==m:
            print("YES")
        else:
            print("NO")