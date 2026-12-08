def nthFormula(n):
    formula = ""
    x = int(input("First Number: "))
    y = int(input("Second Number: "))

    sequenceNumber = x - y
    adjust = x - sequenceNumber

    formula = f"{sequenceNumber} + {adjust}"