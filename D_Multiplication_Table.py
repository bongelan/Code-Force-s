n, x = map(int, input().split())
c = 0

matrix = []

for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

for i in range(n):
    for j in range(n):
        if matrix[i][j] == x:
            c += 1

print(c)