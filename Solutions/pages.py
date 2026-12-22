def read_pages(pages, cursor='A'):
    seen, visited = set(), set()
    accepted, rejected, duplicates = {}, [], []
    while cursor is not None:
        if cursor in visited:
            break
        visited.add(cursor)
        batch, cursor = pages[cursor]
        for key, raw in batch:
            if key in seen:
                duplicates.append(key)
                continue
            seen.add(key)
            try:
                accepted[key] = int(raw)
            except ValueError:
                rejected.append((key,raw))
    return accepted, rejected, duplicates, cursor is None

for last in ('B', None):
    source = {'A': ([(1,'10'),(2,'0')],'B'),
              'B': ([(2,'0'),(3,'bad')],'C'),
              'C': ([(4,'25')],last)}
    good,bad,duplicates,complete = read_pages(source)
    assert good=={1:10,2:0,4:25} and sum(good.values())==35
    assert bad==[(3,'bad')] and duplicates==[2]
    assert complete == (last is None)
    print(good,bad,duplicates,complete)
