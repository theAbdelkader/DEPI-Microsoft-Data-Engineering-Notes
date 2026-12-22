timeouts = [3,3,3]
waits = [1,2]
elapsed = 0
for i, duration in enumerate(timeouts):
    elapsed += duration
    print('attempt',i+1,'ends at',elapsed)
    if i<len(waits):
        elapsed += waits[i]
print('minutes left',20-elapsed)
