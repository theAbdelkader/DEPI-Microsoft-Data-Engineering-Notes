seen = set()
for key in [101,102,101]:
    if key in seen:
        print('duplicate',key)
    seen.add(key)
assert len(seen)==2
