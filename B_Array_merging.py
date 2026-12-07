
t = int(input())

for _ in range(t):
    length = int(input())

    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    def count_frequency(arr):
        dic = {}
        count = 0
        prev = None

        for x in arr:
            if x == prev:
                count += 1
            else:
                count = 1

            dic[x] = max(dic.get(x, 0), count)
            prev = x

        return dic

    da = count_frequency(a)
    db = count_frequency(b)

    ans = 0

    for x in set(da) | set(db):
        ans = max(ans, da.get(x, 0) + db.get(x, 0))

    print(ans)


    
    
    