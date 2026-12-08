def fibbonaciCalculator(n):
    c = 1
    x = 1
    m = 0
    k = 1

    for i in range(n - 1):
        x = m + k
        if c%2 != 0:
            m = x
            c += 1
        elif c%2 == 0:
            k = x
            c += 1

    print(f'The {n} th Fibbonaci number is {x}')