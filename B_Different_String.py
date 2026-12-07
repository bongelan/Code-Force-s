n = int(input())

for i in range(n):
    s = input()

    if len(set(s)) == 1:
        print("NO")
    else:
        m = ''.join(sorted(s))
        if m == s:
            m = m[::-1]

        print("YES")
        print(m)