from decimal import Decimal
a, b = "80", "20"
print(a+b, int(a)+int(b))
print(Decimal("0.1")+Decimal("0.2"))
assert int(a)+int(b) == 100
