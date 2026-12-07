t = int(input())

for _ in range(t):
    s = input()
    s = s[::-1]

    ans = ""

    for i in s:
        if i == "p":
            ans += "q"
        elif i == "q":
            ans += "p"
        else:
            ans += "w"

    print(ans)