s=list(input())
n=input()
m=sorted(input())
ch="".join(m)
s.extend(n)
v="".join(sorted(s))
if ch==v:
    print("YES")
else:
    print("NO")