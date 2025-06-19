n, k, m = map(int, input().split())

counter = 0
while (n >= k):
    preCounter1 = n//k
    n -= (n//k) * k

    temp_k = k
    preCounter2 = temp_k // m
    temp_k -= (temp_k // m) * m

    counter += preCounter1 * preCounter2
    n += temp_k * preCounter1

print(counter)
