n = int(input())
count = 0

for i in range(1, n + 1):
    factors = 0

    for j in range(2, i + 1):
        if i % j == 0:
            is_prime = True

            for k in range(2, int(j ** 0.5) + 1):
                if j % k == 0:
                    is_prime = False
                    break

            if is_prime:
                factors += 1

    if factors == 2:
        count += 1

print(count)