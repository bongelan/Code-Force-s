t= int(input())
n = list(map(int,input().split()))
s1=[]
s2=[]
s3=[]
for i in range(t):
    if n[i]==1:
        s1.append(i+1)
    elif n[i]==2:
        s2.append(i+1)
    else:
        s3.append(i+1)
mini=min(len(s1),len(s2),len(s3))
print(mini)
for i in range(mini):
    print(s1[i],s2[i],s3[i])
       


