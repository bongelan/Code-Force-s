a,b =map(int,input().split())
k,m=map(int,input().split())
l1=list(map(int,input().split()))
l2=list(map(int,input().split()))
ans1=[]
ans2=[]
l2.reverse()
for i in range(k):
    ans1.append(l1[i])
for i in range(m):
    ans2.append(l2[i])
if max(ans1)>=min(ans2):
    print("NO")
else:
    print("YES")
