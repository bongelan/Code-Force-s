k,r = map(int,input().split())
i=1
m=0
while True:
    sum = k*i
    if sum%10==0 or sum%10==r:
        print(i)
        break
    i+=1