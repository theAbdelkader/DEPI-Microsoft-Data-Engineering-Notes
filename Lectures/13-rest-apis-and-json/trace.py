pages = {'A':([1,2],'B'), 'B':([2,3],'B')}
cursor, seen, keys = 'A',set(),set()
while cursor is not None:
    if cursor in seen:
        print('incomplete: repeated cursor',cursor)
        break
    seen.add(cursor)
    rows,cursor = pages[cursor]
    print('duplicate',sorted(set(rows)&keys))
    keys.update(rows)
else:
    print('complete')
print(sorted(keys))
