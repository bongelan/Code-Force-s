n=input()
l=[]
for i in n:
    if i.isdigit():
        l.append(i)
l.sort()
print("+".join(l))