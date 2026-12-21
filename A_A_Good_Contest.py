n = int(input())
l=[]
for i in range(n):
    name, before, after = input().split()
    before = int(before)
    after = int(after)
    if before>=2400 and after>before:
        l.append("yes")
    else:
        l.append('no')
c=0

for i in l:
    if i=="yes":
        c+=1
if c==0:
    print("NO")
else:
    print("YES")
