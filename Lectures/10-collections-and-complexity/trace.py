from collections import Counter
ids = [101, 102, 101, 105, 102]
counts = Counter(ids)
print(list(counts))
print([key for key,n in counts.items() if n>1])
print(counts[999])
