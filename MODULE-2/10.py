def karatsuba(x, y):
    if x < 1000 or y < 1000:
        return x * y
    n = max(len(str(x)), len(str(y)))
    half = n // 2
    p = 10 ** half
    a1 = x // p
    a0 = x - (a1 * p)
    b1 = y // p
    b0 = y - (b1 * p)
    c0 = karatsuba(a0, b0)
    c1 = karatsuba(a0 + a1, b0 + b1)
    c2 = karatsuba(a1, b1)
    return (c2 * 10**(2 * half)) + ((c1 - c2 - c0) * 10**half) + c0

a = int(input("Enter first large integer: "))
b = int(input("Enter second large integer: "))

result = karatsuba(a, b)
print("\nProduct:", result)
