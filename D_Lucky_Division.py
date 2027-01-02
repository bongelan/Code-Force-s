n=int(input())
l=[4, 7, 44, 47, 74, 77,444, 447, 474, 477, 744, 747, 774, 777]
ans=False
for x in l:
    if n%x==0:
        ans=True
        break
if ans:
    print("YES")
else:
    print("NO")