def factorial(n):
    x = 1
    for i in range(n):
      x = x*(n-i)

    print(f'the factorial of {n} is {x}')