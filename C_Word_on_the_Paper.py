t=int(input())
for _ in range(t):
    lst = []
    for i in range(8):
        s = input()
        for j in s:
            if j.isalpha():
                lst.append(j)
    print(*lst, sep="")