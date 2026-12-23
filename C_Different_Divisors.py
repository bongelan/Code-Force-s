def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
for _ in range(int(input())):
        d = int(input())
        a = d + 1
        while not is_prime(a):
            a += 1
        b = a + d
        while not is_prime(b):
            b += 1
        print(a * b)