last = ('10:00',102)
batch = [('10:01',99),('10:00',101),('10:00',105)]
pending = sorted(k for k in batch if k > last)
print(pending)
assert [k[1] for k in pending]==[105,99]
