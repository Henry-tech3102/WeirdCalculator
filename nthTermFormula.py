def nthFormula():
    x = int(input("First Number: "))
    y = int(input("Second Number: "))

    sequenceNumber = y - x
    adjust = x - sequenceNumber
    print(f"The formula for your linear sequence is {sequenceNumber}n+{adjust}")

nthFormula()
