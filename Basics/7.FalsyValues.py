# False Values in Python:
    # False
    # None
    # Zero of any numeric type: 0, 0.0, 0j, Decimal(0), Fraction(0, 1)
    # Empty sequences and collections: '', (), [], {}, set(), range(0)
    # Objects of classes that implement a __bool__() or __len__() method that returns False or 0, respectively.

condition = None  

if condition:
    print("Condition is True")
else:
    print("Condition is False")  