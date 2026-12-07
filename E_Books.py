n, t = map(int, input().split())
a = list(map(int, input().split()))

left = 0
current_sum = 0
max_books = 0

for i in range(n):
    current_sum += a[i]
   
    while current_sum > t:
        current_sum -= a[left]
        left += 1
    max_books = max(max_books, i - left + 1)

print(max_books)