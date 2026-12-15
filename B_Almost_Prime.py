def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False

    return True


n = int(input())
c = 0

for num in range(2, n + 1):
    count = 0

    for i in range(2, num + 1):
        if num % i == 0 and is_prime(i):
            count += 1

    if count == 2:
        c += 1

print(c)