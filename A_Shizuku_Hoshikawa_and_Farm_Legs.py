n= int(input())
for i in range(n):
    m= int(input())
    s=0
    c=m//4
    if m%2!=0:
        print(0)
        continue
    if m%2==0:
        s+=1
    print(s+c)
    