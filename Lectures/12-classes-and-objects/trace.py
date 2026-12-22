class Batch:
    def __init__(self):
        self.errors = []
a = Batch()
b = a
c = Batch()
a.errors.append(104)
saved = a.errors.copy()
print(b.errors,c.errors)
a.errors.clear()
print(b.errors,saved)
