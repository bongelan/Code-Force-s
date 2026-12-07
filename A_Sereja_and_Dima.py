n= int(input())
m=list(map(int,input().split()))
l=0
r=len(m)-1
s=0
d=0
while l<=r:
    if m[l]>m[r]:
        s+=m[l]
        l+=1
    else:
        s+=m[r]
        r-=1
    
    if  l<=r:
        if m[l]>m[r]:
            d+=m[l]
            l+=1
        else:
            d+=m[r]
            r-=1
print(s,d)
    
