n = input()
c = 0

for i in n:
    if i == '4' or i == '7':
        c += 1

s = str(c)

if c > 0 and all(i == '4' or i == '7' for i in s):
    print("YES")
else:
    print("NO")