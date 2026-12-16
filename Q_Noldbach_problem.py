
def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False

    return True


x, k = map(int, input().split())

primes = []

for num in range(2, x + 1):
    prime_flag = True

    for j in range(2, int(num**0.5) + 1):
        if num % j == 0:
            prime_flag = False
            break

    if prime_flag:
        primes.append(num)

count = 0

for i in range(len(primes) - 1):
    total = primes[i] + primes[i + 1] + 1

    if total <= x and is_prime(total):
        count += 1


if count >= k:
    print("YES")
else:
    print("NO")
