batches=[[100],[10,20,None],[None,None]]
total=count=0
for batch in batches:
    known=[v for v in batch if v is not None]
    total+=sum(known)
    count+=len(known)
    print(total,count)
print(round(total/count,2) if count else None)
