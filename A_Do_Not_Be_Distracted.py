t = int(input())

for _ in range(t):
    n = int(input())
    s = input()

    seen = set()
    valid = True

    for i in range(n):
        if s[i] in seen:
            valid = False
            break

        if i < n - 1 and s[i] != s[i + 1]:
            seen.add(s[i])

    if valid:
        print("YES")
    else:
        print("NO")