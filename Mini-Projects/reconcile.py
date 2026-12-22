import csv
import sys
from collections import Counter
from pathlib import Path

def read(path):
    with Path(path).open(encoding="utf-8",newline="") as source:
        return list(csv.DictReader(source))

def profile(rows):
    return len(rows), sum(int(r["amount"]) for r in rows if r["status"]=="paid")

def compare(left,right):
    a,b = (Counter(r["id"] for r in rows) for rows in (left,right))
    return {"before":profile(left),"after":profile(right),
            "missing":dict(a-b),"extra":dict(b-a)}

if __name__=="__main__":
    if len(sys.argv)==3:
        print(compare(read(sys.argv[1]),read(sys.argv[2])))
    else:
        source=read(Path(__file__).resolve().parents[1]/"data/orders.csv")
        same=compare(source,source[::-1])
        changed=compare(source,source[:-1]+[source[1]])
        assert not same['missing'] and not same['extra']
        assert changed['before']==changed['after']==(5,280)
        assert changed['missing']=={'105':1} and changed['extra']=={'102':1}
        print(same,changed,sep="\n")
