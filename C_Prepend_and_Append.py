n = int(input())
for i in range(n):
    m=int(input())
    s=input()
    l=0
    r=m-1
    while l<r and s[l]!=s[r]:
        l+=1
        r+=1
    print(r-l+1)
            

        
