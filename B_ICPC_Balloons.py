n = int(input())

lucky = [4, 7, 44, 47, 74, 77,
         444, 447, 474, 477, 744, 747, 774, 777]

found = False

for x in lucky:
    if n % x == 0:
        found = True
        break

if found:
    print("YES")
else:
    print("NO")