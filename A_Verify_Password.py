n= int(input())
for i in range(n):
    m =int(input())
    s=input()
    v= "".join(sorted(s))
    if v==s:
        print("YES")
    else:
        print("NO")