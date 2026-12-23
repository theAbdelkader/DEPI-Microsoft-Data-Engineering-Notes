"""Self-contained practice examples. No external database. Run from repository root."""
from pathlib import Path
import sys
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
SETUP = """-- Run this whole file in a fresh practice connection.
CREATE TEMP TABLE customers (id INTEGER PRIMARY KEY, city TEXT);
CREATE TEMP TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(id),
    amount INTEGER CHECK (amount >= 0),
    status TEXT NOT NULL,
    day TEXT NOT NULL
);
INSERT INTO customers VALUES (1,'Cairo'),(2,'Giza'),(3,'Cairo'),(4,'Suez');
INSERT INTO orders VALUES
    (101,1,120,'paid','2026-01-01'),
    (102,2,80,'paid','2026-01-01'),
    (103,1,40,'cancelled','2026-01-02'),
    (104,3,NULL,'pending','2026-01-02'),
    (105,1,80,'paid','2026-01-03');"""

def lesson_8():
    import math, copy, logging, json, csv
    from pathlib import Path
    from datetime import datetime
    from itertools import islice
    from collections import Counter
    from urllib.parse import urlencode
    from decimal import Decimal, ROUND_HALF_UP
    print('(8.1) type(x)')
    print(type(8).__name__)
    print(type("8").__name__)
    print('(8.2) repr(x)')
    print(repr("Cairo"))
    print(repr(" Cairo "))
    print('(8.3) int(x)')
    print(int("007"))
    print(int(7.9))
    print('(8.4) float(x)')
    print(float("12.50"))
    print(0.1+0.2)
    print('(8.5) str(x)')
    print(str(7))
    print(str(7).zfill(3))
    print('(8.6) bool(x)')
    print(bool(0))
    print(bool("0"))
    print('(8.7) divmod(a,b)')
    print(divmod(23,5))
    print(divmod(20,5))
    print('(8.8) round(x,n)')
    print(round(2.5))
    print(round(3.5))
    print('(8.9) Decimal.quantize')
    print(Decimal("0.005").quantize(Decimal("0.01"),rounding=ROUND_HALF_UP))
    print(Decimal("0.015").quantize(Decimal("0.01"),rounding=ROUND_HALF_UP))
    print('(8.10) abs(x)')
    print(abs(-15))
    print(abs(15))

def lesson_9():
    import math, copy, logging, json, csv
    from pathlib import Path
    from datetime import datetime
    from itertools import islice
    from collections import Counter
    from urllib.parse import urlencode
    from decimal import Decimal, ROUND_HALF_UP
    print('(9.1) range(start,stop,step)')
    print(list(range(1,5)))
    print(list(range(5,0,-2)))
    print('(9.2) enumerate(xs,start)')
    print(list(enumerate(["A","B"])))
    print(list(enumerate(["A","B"],start=2)))
    print('(9.3) zip(a,b)')
    print(list(zip([1,2],["x","y"])))
    print(list(zip([1,2],["x"])))
    print('(9.4) any(xs)')
    print(any(x<0 for x in [4,-1]))
    print(any([]))
    print('(9.5) all(xs)')
    print(all(x>0 for x in [2,0]))
    print(all([]))
    print('(9.6) sum(xs)')
    print(sum([80,120,80]))
    print(sum(x>0 for x in [80,0,120]))
    print('(9.7) min / max')
    print(max([2,8,4]))
    print(min([],default=None))

def lesson_10():
    import math, copy, logging, json, csv
    from pathlib import Path
    from datetime import datetime
    from itertools import islice
    from collections import Counter
    from urllib.parse import urlencode
    from decimal import Decimal, ROUND_HALF_UP
    print('(10.1) len / set')
    print(len([7,7,9]))
    print(len(set([7,7,9])))
    print('(10.2) sorted(key=)')
    print(sorted(["2","11","3"]))
    print(sorted(["2","11","3"],key=int))
    print('(10.3) dict.get')
    print({"a":0}.get("a",9))
    print({"a":0}.get("b",9))
    print('(10.4) dict.items')
    print(list({"a":2,"b":1}.items()))
    print([k for k,v in {"a":2,"b":1}.items() if v>1])
    print('(10.5) set.difference')
    print(sorted({1,2,3}.difference({2,4})))
    print(sorted({2,4}.difference({1,2,3})))
    print('(10.6) Counter')
    print(Counter(["a","b","a"]))
    print(Counter(["a","b","a"]).most_common(1))
    print('(10.7) str.split / join')
    print("7,,paid".split(","))
    print("-".join(["2026","01","03"]))

def lesson_11():
    import math, copy, logging, json, csv
    from pathlib import Path
    from datetime import datetime
    from itertools import islice
    from collections import Counter
    from urllib.parse import urlencode
    from decimal import Decimal, ROUND_HALF_UP
    print('(11.1) callable')
    print(callable(int))
    print(callable(int("3")))
    print('(11.2) isinstance')
    print(isinstance(3,int))
    print(isinstance(True,int))
    print('(11.3) map')
    print(list(map(int,["1","2"])))
    print(list(map(str.strip,[" a "," b"])))
    print('(11.4) filter')
    print(list(filter(None,[0,None,2])))
    print([v for v in [0,None,2] if v is not None])
    print('(11.5) math.isclose')
    print(math.isclose(0.1+0.2,0.3))
    print(math.isclose(0.000001,0,abs_tol=0.00001))

def lesson_12():
    import math, copy, logging, json, csv
    from pathlib import Path
    from datetime import datetime
    from itertools import islice
    from collections import Counter
    from urllib.parse import urlencode
    from decimal import Decimal, ROUND_HALF_UP
    print('(12.1) getattr')
    print(getattr(" a ","strip")())
    print(getattr("x","city",None))
    print('(12.2) hasattr')
    print(hasattr([],"append"))
    print(hasattr((),"append"))
    print('(12.3) is / ==')
    print([1]==[1])
    print([1] is [1])
    print('(12.4) copy / deepcopy')
    print(copy.copy([[1],[2]]))
    print(copy.deepcopy([[1],[2]]))

def lesson_13():
    import math, copy, logging, json, csv
    from pathlib import Path
    from datetime import datetime
    from itertools import islice
    from collections import Counter
    from urllib.parse import urlencode
    from decimal import Decimal, ROUND_HALF_UP
    print('(13.1) json.loads')
    print(json.loads('{"value":null}'))
    print(json.loads('[true,3]'))
    print('(13.2) json.dumps')
    print(json.dumps({"paid":True}))
    print(json.dumps({"city":"مصر"},ensure_ascii=False))
    print('(13.3) urlencode')
    print(urlencode({"city":"New Cairo"}))
    print(urlencode({"q":"a&b"}))
    print('(13.4) dict.get vs []')
    print({"next":None}.get("next","absent"))
    print({}.get("next","absent"))

def lesson_14():
    print('(14.1) PRIMARY KEY')
    query('', 'SELECT id,COUNT(*) AS n FROM orders GROUP BY id HAVING COUNT(*)>1')
    print('(14.2) FOREIGN KEY')
    query('', 'SELECT o.id FROM orders o LEFT JOIN customers c ON c.id=o.customer_id WHERE c.id IS NULL')
    print('(14.3) UNIQUE')
    query('', 'SELECT city,COUNT(*) AS n FROM customers GROUP BY city HAVING COUNT(*)>1')
    print('(14.4) CHECK')
    query('', "SELECT id FROM orders WHERE amount<0 OR (status='paid' AND amount IS NULL)")

def lesson_15():
    print('(15.1) CAST')
    query('', "SELECT CAST('007' AS INTEGER) AS number_value, '007' AS text_value")
    print('(15.2) INSERT')
    query("INSERT INTO orders VALUES (106,1,50,'paid','2026-01-04');", 'SELECT COUNT(*) AS n FROM orders')
    print('(15.3) UPDATE')
    query("UPDATE orders SET status='cancelled' WHERE id=102;", "SELECT SUM(amount) AS paid FROM orders WHERE status='paid'")
    print('(15.4) DELETE')
    query('DELETE FROM orders WHERE id=104;', 'SELECT COUNT(*) AS n,COUNT(amount) AS known FROM orders')

def lesson_16():
    print('(16.1) DISTINCT')
    query('', 'SELECT DISTINCT status FROM orders ORDER BY status')
    print('(16.2) IN / BETWEEN')
    query('', "SELECT id FROM orders WHERE status IN ('paid','pending') AND amount BETWEEN 80 AND 120 ORDER BY id")
    print('(16.3) LIKE')
    query('', "SELECT id,city FROM customers WHERE city LIKE 'C%' ORDER BY id")
    print('(16.4) TRIM / LOWER / UPPER')
    query('', "SELECT LOWER(TRIM(' PAID ')) AS clean, UPPER('city') AS title")
    print('(16.5) SUBSTR / REPLACE')
    query('', "SELECT id,SUBSTR(day,1,7) AS month_key, REPLACE(day,'-','/') AS display_day FROM orders WHERE id=101")
    print('(16.6) LENGTH')
    query('', "SELECT LENGTH('paid') AS a,LENGTH('paid ') AS b")
    print('(16.7) ORDER BY / LIMIT')
    query('', "SELECT id,amount FROM orders WHERE status='paid' ORDER BY amount DESC,id LIMIT 2")
    print('(16.8) DATE')
    query('', "SELECT day,date(day,'+7 days') AS later FROM orders WHERE id=101")

def lesson_17():
    print('(17.1) COUNT')
    query('', 'SELECT COUNT(*) AS n,COUNT(amount) AS known,COUNT(DISTINCT amount) AS different FROM orders')
    print('(17.2) SUM / TOTAL')
    query('', 'SELECT SUM(amount) AS a,TOTAL(amount) AS b FROM orders WHERE id=999')
    print('(17.3) AVG')
    query('', 'SELECT AVG(amount) AS known,AVG(COALESCE(amount,0)) AS all_rows FROM orders')
    print('(17.4) COALESCE')
    query('', 'SELECT id,COALESCE(amount,99) AS shown FROM orders WHERE id IN (101,104) ORDER BY id')
    print('(17.5) NULLIF')
    query('', 'SELECT 100.0/NULLIF(0,0) AS absent,100.0/NULLIF(2,0) AS known')
    print('(17.6) CASE WHEN')
    query('', "SELECT id,CASE WHEN amount IS NULL THEN 'unknown' WHEN amount>=100 THEN 'large' ELSE 'small' END AS band FROM orders ORDER BY id")
    print('(17.7) ROUND / ABS')
    query('', "SELECT ROUND(AVG(amount),2) AS a,ABS(SUM(amount)-300) AS gap FROM orders WHERE status='paid'")
    print('(17.8) MIN / MAX')
    query('', "SELECT MIN(amount) AS low,MAX(amount) AS high FROM orders WHERE status='paid'")

def lesson_18():
    print('(18.1) GROUP BY')
    query('', 'SELECT status,COUNT(*) AS n,SUM(amount) AS amount FROM orders GROUP BY status ORDER BY status')
    print('(18.2) HAVING')
    query('', 'SELECT amount,COUNT(*) AS n FROM orders WHERE amount IS NOT NULL GROUP BY amount HAVING COUNT(*)>1')
    print('(18.3) Conditional SUM')
    query('', "SELECT customer_id,SUM(CASE WHEN status='paid' THEN 1 ELSE 0 END) AS paid FROM orders GROUP BY customer_id ORDER BY customer_id")
    print('(18.4) Weighted average')
    query('', "WITH g AS (SELECT customer_id,SUM(amount) AS s,COUNT(amount) AS n FROM orders WHERE status='paid' GROUP BY customer_id) SELECT ROUND(SUM(s)*1.0/SUM(n),2) AS avg_order,AVG(s*1.0/n) AS avg_of_means FROM g")

def lesson_19():
    print('(19.1) INNER JOIN')
    query('', 'SELECT o.id,c.city FROM orders o INNER JOIN customers c ON c.id=o.customer_id ORDER BY o.id')
    print('(19.2) LEFT JOIN')
    query('', "SELECT c.id,COUNT(o.id) AS n FROM customers c LEFT JOIN orders o ON c.id=o.customer_id AND o.status='paid' GROUP BY c.id ORDER BY c.id")
    print('(19.3) CROSS JOIN')
    query('', 'SELECT COUNT(*) AS pairs FROM customers CROSS JOIN orders')
    print('(19.4) Self join')
    query('', 'SELECT a.id AS older,b.id AS newer FROM orders a JOIN orders b ON a.customer_id=b.customer_id AND a.day<b.day ORDER BY a.id,b.id')
    print('(19.5) Anti join')
    query('', 'SELECT c.id FROM customers c LEFT JOIN orders o ON c.id=o.customer_id WHERE o.id IS NULL')

def lesson_20():
    print('(20.1) EXISTS')
    query('', "SELECT c.id FROM customers c WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id=c.id AND o.status='paid') ORDER BY c.id")
    print('(20.2) NOT EXISTS')
    query('', "SELECT c.id FROM customers c WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id=c.id AND o.status='paid') ORDER BY c.id")
    print('(20.3) WITH')
    query('', "WITH totals AS (SELECT customer_id,SUM(amount) AS s FROM orders WHERE status='paid' GROUP BY customer_id) SELECT * FROM totals WHERE s>(SELECT AVG(s) FROM totals)")
    print('(20.4) UNION / UNION ALL')
    query('', 'SELECT 80 AS amount UNION SELECT 80')
    print('(20.5) INTERSECT')
    query('', "SELECT customer_id FROM orders WHERE status='paid' INTERSECT SELECT customer_id FROM orders WHERE status='cancelled'")
    print('(20.6) EXCEPT')
    query('', 'SELECT id FROM customers EXCEPT SELECT customer_id FROM orders')

def lesson_21():
    print('(21.1) ROW_NUMBER')
    query('', 'SELECT id,ROW_NUMBER() OVER(PARTITION BY customer_id ORDER BY day DESC,id DESC) AS rn FROM orders ORDER BY customer_id,rn')
    print('(21.2) RANK / DENSE_RANK')
    query('', 'SELECT id,amount,RANK() OVER(ORDER BY amount DESC) AS r,DENSE_RANK() OVER(ORDER BY amount DESC) AS d FROM orders WHERE amount IS NOT NULL ORDER BY amount DESC,id')
    print('(21.3) LAG / LEAD')
    query('', 'SELECT id,LAG(amount) OVER(ORDER BY day,id) AS prev,LEAD(amount) OVER(ORDER BY day,id) AS following FROM orders WHERE customer_id=1 ORDER BY day,id')
    print('(21.4) FIRST_VALUE / LAST_VALUE')
    query('', 'SELECT id,FIRST_VALUE(id) OVER w AS first_order,LAST_VALUE(id) OVER w AS last_order FROM orders WHERE customer_id=1 WINDOW w AS (ORDER BY day,id ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) ORDER BY day,id')
    print('(21.5) Moving average')
    query('', "SELECT id,ROUND(AVG(amount) OVER(ORDER BY day,id ROWS BETWEEN 1 PRECEDING AND CURRENT ROW),2) AS last_two FROM orders WHERE status='paid' ORDER BY day,id")
    print('(21.6) NTILE')
    query('', 'SELECT id,NTILE(2) OVER(ORDER BY amount DESC,id) AS bucket FROM orders WHERE amount IS NOT NULL ORDER BY amount DESC,id')

def lesson_22():
    print('(22.1) BEGIN / ROLLBACK')
    query('BEGIN;UPDATE orders SET amount=700 WHERE id=101;ROLLBACK;', 'SELECT amount FROM orders WHERE id=101')
    print('(22.2) SAVEPOINT')
    query('BEGIN;UPDATE orders SET amount=121 WHERE id=101;SAVEPOINT step;UPDATE orders SET amount=1 WHERE id=101;ROLLBACK TO step;COMMIT;', 'SELECT amount FROM orders WHERE id=101')

def lesson_23():
    print('(23.1) EXPLAIN QUERY PLAN')
    query('CREATE INDEX ix ON orders(customer_id,day);', 'EXPLAIN QUERY PLAN SELECT day FROM orders WHERE customer_id=1 ORDER BY day')
    print('(23.2) Range filter')
    query('', "SELECT id FROM orders WHERE day>='2026-01-01' AND day<'2026-01-03' ORDER BY id")

def lesson_24():
    print('(24.1) CREATE VIEW')
    query("CREATE TEMP VIEW paid AS SELECT id,amount FROM orders WHERE status='paid';", 'SELECT SUM(amount) AS total FROM paid')
    print('(24.2) Trigger')
    query("CREATE TEMP TRIGGER no_negative BEFORE UPDATE OF amount ON orders WHEN NEW.amount < 0 BEGIN SELECT RAISE(ABORT,'invalid amount'); END;UPDATE orders SET amount=81 WHERE id=102;", 'SELECT amount FROM orders WHERE id=102')

def lesson_31():
    import math, copy, logging, json, csv
    from pathlib import Path
    from datetime import datetime
    from itertools import islice
    from collections import Counter
    from urllib.parse import urlencode
    from decimal import Decimal, ROUND_HALF_UP
    import numpy as np
    print('(31.1) np.arange')
    print(np.arange(1,8,2))
    print(np.linspace(1,7,4))
    print('(31.2) np.zeros / ones')
    print(np.zeros((2,3),dtype=int))
    print(np.ones((3,1),dtype=float))
    print('(31.3) reshape')
    print(np.arange(6).reshape(2,3))
    print(np.arange(6).reshape(3,-1))
    print('(31.4) astype')
    print(np.array(["2","3"]).astype(int))
    print(np.array([1.9,2.1]).astype(int))
    print('(31.5) np.concatenate / stack')
    print(np.concatenate(([1,2],[3,4])))
    print(np.stack(([1,2],[3,4])))
    print('(31.6) np.where')
    print(np.where(np.array([-2,0,4])<0,0,1))
    print(np.where(np.array([-2,0,4])<0)[0])

def lesson_32():
    import math, copy, logging, json, csv
    from pathlib import Path
    from datetime import datetime
    from itertools import islice
    from collections import Counter
    from urllib.parse import urlencode
    from decimal import Decimal, ROUND_HALF_UP
    import numpy as np
    print('(32.1) np.mean / median')
    print(np.mean([8,9,10,11,500]))
    print(np.median([8,9,10,11,500]))
    print('(32.2) np.std')
    print(np.std([2,4,6]))
    print(np.std([2,4,6],ddof=1))
    print('(32.3) np.percentile')
    print(np.percentile([0,10,20,30,40],50))
    print(np.percentile([0,10,20,30,40],95))
    print('(32.4) np.nanmean')
    print(np.mean([1,np.nan,5]))
    print(np.nanmean([1,np.nan,5]))
    print('(32.5) np.clip')
    print(np.clip([-4,8,90],0,20))
    print(np.clip([-4,8,90],0,100))
    print('(32.6) np.sum(axis)')
    print(np.sum([[1,2],[3,4]],axis=0))
    print(np.sum([[1,2],[3,4]],axis=1,keepdims=True))

def lesson_33():
    import math, copy, logging, json, csv
    from pathlib import Path
    from datetime import datetime
    from itertools import islice
    from collections import Counter
    from urllib.parse import urlencode
    from decimal import Decimal, ROUND_HALF_UP
    import pandas as pd
    df = pd.read_csv(ROOT / "data/orders.csv")
    customers = pd.read_csv(ROOT / "data/customers.csv")
    print('(33.1) read_csv')
    print(pd.read_csv(ROOT / "data/orders.csv",nrows=2))
    print(pd.read_csv(ROOT / "data/orders.csv",usecols=["id","status"]))
    print('(33.2) head / tail')
    print(df.head(1))
    print(df.tail(1))
    print('(33.3) shape / dtypes')
    print(df.shape)
    print(df.dtypes)
    print('(33.4) loc / iloc')
    print(df.loc[df.status.eq("paid"),["id","amount"]])
    print(df.iloc[:2,[0,2]])
    print('(33.5) describe')
    print(df.amount.describe())
    print(df.status.describe())
    print('(33.6) value_counts')
    print(df.status.value_counts())
    print(df.status.value_counts(normalize=True,dropna=False))

def lesson_34():
    import math, copy, logging, json, csv
    from pathlib import Path
    from datetime import datetime
    from itertools import islice
    from collections import Counter
    from urllib.parse import urlencode
    from decimal import Decimal, ROUND_HALF_UP
    import pandas as pd
    df = pd.read_csv(ROOT / "data/orders.csv")
    customers = pd.read_csv(ROOT / "data/customers.csv")
    print('(34.1) isna / notna')
    print(df.isna().sum())
    print(df[df.amount.notna()].id.tolist())
    print('(34.2) str.strip / lower')
    print(pd.Series([" PAID ","Paid"]).str.strip())
    print(pd.Series([" PAID ","Paid"]).str.strip().str.lower())
    print('(34.3) to_numeric')
    print(pd.to_numeric(pd.Series(["12","?"]),errors="coerce"))
    print(pd.to_numeric(pd.Series(["12","0"])))
    print('(34.4) to_datetime')
    print(pd.to_datetime(["2026-01-03"],format="%Y-%m-%d"))
    print(pd.to_datetime(["2026-02-30"],errors="coerce"))
    print('(34.5) duplicated / drop_duplicates')
    print(df.customer_id.duplicated(keep=False).tolist())
    print(df.drop_duplicates("customer_id").id.tolist())
    print('(34.6) fillna / dropna')
    print(df.amount.fillna(0).mean())
    print(df.amount.dropna().mean())

def lesson_35():
    import math, copy, logging, json, csv
    from pathlib import Path
    from datetime import datetime
    from itertools import islice
    from collections import Counter
    from urllib.parse import urlencode
    from decimal import Decimal, ROUND_HALF_UP
    import pandas as pd
    df = pd.read_csv(ROOT / "data/orders.csv")
    customers = pd.read_csv(ROOT / "data/customers.csv")
    print('(35.1) merge')
    print(df.merge(customers,left_on="customer_id",right_on="id",validate="many_to_one").city.tolist())
    print(df.merge(customers,how="outer",left_on="customer_id",right_on="id",indicator=True)["_merge"].value_counts())
    print('(35.2) concat')
    print(pd.concat([df.head(1),df.head(1)]).index.tolist())
    print(pd.concat([df.head(1),df.head(1)],ignore_index=True).index.tolist())
    print('(35.3) groupby.agg')
    print(df.groupby("customer_id").amount.agg(["size","count"]))
    print(df.groupby("customer_id").amount.sum(min_count=1))
    print('(35.4) transform')
    print(df.groupby("customer_id").amount.transform("size").tolist())
    print(df.groupby("customer_id").amount.transform("mean").tolist())
    print('(35.5) pivot_table')
    print(df.pivot_table(index="customer_id",columns="status",values="id",aggfunc="size"))
    print(pd.crosstab(df.customer_id,df.status))
    print('(35.6) sort_values')
    print(df.sort_values(["amount","id"],ascending=[False,True]).id.tolist())
    print(df.nlargest(2,"amount",keep="all").id.tolist())

def lesson_36():
    import math, copy, logging, json, csv
    from pathlib import Path
    from datetime import datetime
    from itertools import islice
    from collections import Counter
    from urllib.parse import urlencode
    from decimal import Decimal, ROUND_HALF_UP
    print('(36.1) iter / next')
    print(next(iter([10,20])))
    print(next(iter([]),"done"))
    print('(36.2) islice')
    print(list(islice(range(1000000),3)))
    print(list(islice(range(20),2,8,2)))
    print('(36.3) csv.reader')
    print(next(csv.reader(['7,"A,B",2'])))
    print(next(csv.reader(['7;Cairo;2'],delimiter=";")))
    print('(36.4) Path')
    print((ROOT / "data/orders.csv").suffix)
    print((ROOT / "data/orders.csv").stem)

def lesson_37():
    import math, copy, logging, json, csv
    from pathlib import Path
    from datetime import datetime
    from itertools import islice
    from collections import Counter
    from urllib.parse import urlencode
    from decimal import Decimal, ROUND_HALF_UP
    print('(37.1) Path.exists / is_file')
    print((ROOT / "data").exists())
    print((ROOT / "data").is_file())
    print('(37.2) json.dumps(sort_keys)')
    print(json.dumps({"b":2,"a":1}))
    print(json.dumps({"b":2,"a":1},sort_keys=True))
    print('(37.3) datetime.fromisoformat')
    print(datetime.fromisoformat("2026-01-03T09:00:00").tzinfo)
    print(datetime.fromisoformat("2026-01-03T09:00:00+00:00").tzinfo)
    print('(37.4) logging.getLevelName')
    print(logging.getLevelName(20))
    print(logging.getLevelName(40))

def query(before, statement):
    db = sqlite3.connect(":memory:")
    try:
        db.executescript(SETUP)
        if before:
            db.executescript(before)
        result = db.execute(statement)
        print(" | ".join(col[0] for col in result.description))
        rows = result.fetchall()
        if not rows:
            print("(0 rows)")
        for row in rows:
            print(" | ".join("NULL" if x is None else str(x) for x in row))
    finally:
        db.close()


LESSONS = {
    8: lesson_8,
    9: lesson_9,
    10: lesson_10,
    11: lesson_11,
    12: lesson_12,
    13: lesson_13,
    14: lesson_14,
    15: lesson_15,
    16: lesson_16,
    17: lesson_17,
    18: lesson_18,
    19: lesson_19,
    20: lesson_20,
    21: lesson_21,
    22: lesson_22,
    23: lesson_23,
    24: lesson_24,
    31: lesson_31,
    32: lesson_32,
    33: lesson_33,
    34: lesson_34,
    35: lesson_35,
    36: lesson_36,
    37: lesson_37
}

if __name__ == "__main__":
    if sys.argv[1:] == ["--list"] or not sys.argv[1:]:
        print("Choose a lesson:", *LESSONS)
    elif sys.argv[1:] == ["--all"]:
        for lesson in LESSONS.values():
            lesson()
    elif len(sys.argv) == 2 and sys.argv[1].isdigit() and int(sys.argv[1]) in LESSONS:
        LESSONS[int(sys.argv[1])]()
    else:
        raise SystemExit("Use --list, --all or a listed lesson number.")
