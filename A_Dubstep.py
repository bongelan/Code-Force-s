s = input()
l = []
i = 0

while i < len(s):
    if s[i:i+3] == "WUB":
        if len(l) != 0 and l[-1] != " ":
            l.append(" ")
        i += 3

    else:
        l.append(s[i])
        i += 1

print("".join(l).strip())