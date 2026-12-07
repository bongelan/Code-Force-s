s=input()
c=0
m=0
for i in s:
    if i.isupper():
        c+=1
    else:
        m+=1
if c>m:
    print(s.upper())
else:
    print(s.lower())