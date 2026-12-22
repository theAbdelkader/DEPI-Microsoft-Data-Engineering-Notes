events = [('10:00',101),('10:00',102),('10:00',105),('10:01',99)]
cursor = events[1]
print('time only', [e for e in events if e[0]>cursor[0]])
print('pair', [e for e in events if e>cursor])
