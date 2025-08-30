def fibonacci(n):
    if n <= 1:
        return n
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
i = int(input("entrer le nombre  : "))
res = fibonacci(i)
print(res)
