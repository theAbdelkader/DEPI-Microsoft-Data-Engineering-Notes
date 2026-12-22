def collect(x, errors=None):
    if errors is None:
        errors = []
    errors.append(x)
    return errors

print(collect('A'))
print(collect('B'))
shared = []
collect('A',shared)
print(collect('B',shared))
