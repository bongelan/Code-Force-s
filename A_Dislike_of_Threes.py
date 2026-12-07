t= int(input())
l=[]
for i in range(t):
    k = int(input())
    i=1
    count=0
    while count<k:
        if i%3!=0 and i%10!=3:
            count+=1
        if k== count:
            print(i)
        i+=1