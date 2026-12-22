class Counter:
    def __init__(self):
        self.errors = []

    def reject(self, row):
        self.errors.append(row)

a, b = Counter(), Counter()
a.reject(104)
print(a.errors, b.errors)
assert not b.errors
