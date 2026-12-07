n = int(input())
m=list(map(int,input().split()))
m.sort()
if len(m)>2:

    print(m[0],m[1],m[2])
else:
    print(m[0],m[1])