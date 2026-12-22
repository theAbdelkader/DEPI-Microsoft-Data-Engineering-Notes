# Offline fixtures: no API key or external service.
pages = {1: {'ids':[1,2], 'next':2}, 2: {'ids':[2,3], 'next':None}}
cursor, visited, ids = 1, set(), set()
while cursor is not None:
    if cursor in visited:
        raise ValueError('cursor loop')
    visited.add(cursor)
    page = pages[cursor]
    ids.update(page['ids'])
    cursor = page['next']
print(sorted(ids))
assert len(ids)==3
