n= int(input())
l=list(map(int,input().split()))
total=0
finished= False
while True:
    for i in range(len(l)):
        total+=l[i]
        if total>=n:
            finished=True
            print(i+1)
            break
    if finished==True:

        break
   