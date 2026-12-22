def spend(events, decision):
    return sum(v for happened,available,v in events
               if happened<decision and available<decision)

events=[(8,8,50),(9,11,20),(12,12,80)]
assert spend(events,10)==50
assert spend(events+[(13,13,500)],10)==50
assert spend(events,11)==50  # strict cutoff
assert spend(events,12)==70
print([spend(events,t) for t in (10,11,12,13)])
