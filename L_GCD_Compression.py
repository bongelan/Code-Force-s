
t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    odd = []
    even = []

    for i in range(2 * n):
        if a[i] % 2 == 0:
            even.append(i + 1)
        else:
            odd.append(i + 1)

    
    if len(odd) % 2 == 1:
        odd.pop()
        even.pop()
    else:
        if len(odd) >= 2:
            odd.pop()
            odd.pop()
        else:
            even.pop()
            even.pop()

    
    for i in range(0, len(odd), 2):
        print(odd[i], odd[i + 1])

    
    for i in range(0, len(even), 2):
        print(even[i], even[i + 1])
