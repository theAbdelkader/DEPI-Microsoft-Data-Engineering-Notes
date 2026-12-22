# In-memory illustration, not a Kafka client.
events = [(18,'A',120),(19,'B',80),(19,'B',80)]
ledger = {}
for offset, event_id, amount in events:
    ledger.setdefault(event_id,amount)
    print('next offset',offset+1,'total',sum(ledger.values()))
assert sum(ledger.values())==200
