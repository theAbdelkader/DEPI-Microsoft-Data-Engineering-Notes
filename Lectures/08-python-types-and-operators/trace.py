from decimal import Decimal, ROUND_HALF_UP
values = [Decimal("0.005")] * 3
def money(x):
    return x.quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)
print(sum(money(x) for x in values))
print(money(sum(values)))
