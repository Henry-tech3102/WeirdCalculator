def double_factorial(n):
    x = 1
    for i in range(n):
        x = x * (n - (i * 2))

    print(f'the double factorial of {n} is {x}')