# Functions & query lab

لو بتدور على اسم معين افتح البحث في الصفحة واكتبه. لو بتتعلم لأول مرة افتح رقم المحاضرة وهتلاقي تحت كل مثال النتيجة والفرق بين الاختيارات. شغّل الأوامر من جذر المشروع. مفيش اتصال بسيرفر. كل تجربة SQL بتاخد جداول خاصة بيها في الذاكرة وبتختفي بعد ما تخلص. أمثلة Pandas وNumPy محتاجة المكتبات الموجودة في requirements.txt.

```powershell
python tools/functions.py --list
python tools/functions.py 8
python tools/functions.py 21
python tools/functions.py 34
```

## Index

- [08-python-types-and-operators](../Lectures/08-python-types-and-operators/README.md) · `type(x)`, `repr(x)`, `int(x)`, `float(x)`, `str(x)`, `bool(x)`, `divmod(a,b)`, `round(x,n)`, `Decimal.quantize`, `abs(x)`
- [09-conditions-and-loops](../Lectures/09-conditions-and-loops/README.md) · `range(start,stop,step)`, `enumerate(xs,start)`, `zip(a,b)`, `any(xs)`, `all(xs)`, `sum(xs)`, `min / max`
- [10-collections-and-complexity](../Lectures/10-collections-and-complexity/README.md) · `len / set`, `sorted(key=)`, `dict.get`, `dict.items`, `set.difference`, `Counter`, `str.split / join`
- [11-functions-and-errors](../Lectures/11-functions-and-errors/README.md) · `callable`, `isinstance`, `map`, `filter`, `math.isclose`
- [12-classes-and-objects](../Lectures/12-classes-and-objects/README.md) · `getattr`, `hasattr`, `is / ==`, `copy / deepcopy`
- [13-rest-apis-and-json](../Lectures/13-rest-apis-and-json/README.md) · `json.loads`, `json.dumps`, `urlencode`, `dict.get vs []`
- [14-relational-design](../Lectures/14-relational-design/README.md) · `PRIMARY KEY`, `FOREIGN KEY`, `UNIQUE`, `CHECK`
- [15-sql-dialects-and-ddl](../Lectures/15-sql-dialects-and-ddl/README.md) · `CAST`, `INSERT`, `UPDATE`, `DELETE`
- [16-select-and-filtering](../Lectures/16-select-and-filtering/README.md) · `DISTINCT`, `IN / BETWEEN`, `LIKE`, `TRIM / LOWER / UPPER`, `SUBSTR / REPLACE`, `LENGTH`, `ORDER BY / LIMIT`, `DATE`
- [17-nulls-and-aggregation](../Lectures/17-nulls-and-aggregation/README.md) · `COUNT`, `SUM / TOTAL`, `AVG`, `COALESCE`, `NULLIF`, `CASE WHEN`, `ROUND / ABS`, `MIN / MAX`
- [18-grouping-and-having](../Lectures/18-grouping-and-having/README.md) · `GROUP BY`, `HAVING`, `Conditional SUM`, `Weighted average`
- [19-joins-and-fanout](../Lectures/19-joins-and-fanout/README.md) · `INNER JOIN`, `LEFT JOIN`, `CROSS JOIN`, `Self join`, `Anti join`
- [20-subqueries-and-ctes](../Lectures/20-subqueries-and-ctes/README.md) · `EXISTS`, `NOT EXISTS`, `WITH`, `UNION / UNION ALL`, `INTERSECT`, `EXCEPT`
- [21-window-functions](../Lectures/21-window-functions/README.md) · `ROW_NUMBER`, `RANK / DENSE_RANK`, `LAG / LEAD`, `FIRST_VALUE / LAST_VALUE`, `Moving average`, `NTILE`
- [22-transactions-and-isolation](../Lectures/22-transactions-and-isolation/README.md) · `BEGIN / ROLLBACK`, `SAVEPOINT`
- [23-indexes-and-query-plans](../Lectures/23-indexes-and-query-plans/README.md) · `EXPLAIN QUERY PLAN`, `Range filter`
- [24-views-and-database-logic](../Lectures/24-views-and-database-logic/README.md) · `CREATE VIEW`, `Trigger`
- [31-numpy-arrays](../Lectures/31-numpy-arrays/README.md) · `np.arange`, `np.zeros / ones`, `reshape`, `astype`, `np.concatenate / stack`, `np.where`
- [32-broadcasting-and-statistics](../Lectures/32-broadcasting-and-statistics/README.md) · `np.mean / median`, `np.std`, `np.percentile`, `np.nanmean`, `np.clip`, `np.sum(axis)`
- [33-pandas-inspection](../Lectures/33-pandas-inspection/README.md) · `read_csv`, `head / tail`, `shape / dtypes`, `loc / iloc`, `describe`, `value_counts`
- [34-cleaning-with-pandas](../Lectures/34-cleaning-with-pandas/README.md) · `isna / notna`, `str.strip / lower`, `to_numeric`, `to_datetime`, `duplicated / drop_duplicates`, `fillna / dropna`
- [35-merge-and-groupby](../Lectures/35-merge-and-groupby/README.md) · `merge`, `concat`, `groupby.agg`, `transform`, `pivot_table`, `sort_values`
- [36-generators-and-files](../Lectures/36-generators-and-files/README.md) · `iter / next`, `islice`, `csv.reader`, `Path`
- [37-python-data-jobs](../Lectures/37-python-data-jobs/README.md) · `Path.exists / is_file`, `json.dumps(sort_keys)`, `datetime.fromisoformat`, `logging.getLevelName`

## Dialects

النماذج دي بتفترض قيمة اسمها d من نوع تاريخ حقيقي ومبلغ amount رقمي. استخدم علامات الاقتباس المناسبة لو الاسم كلمة محجوزة. رتّب بعمود فريد في آخر ترتيبك لما تختار عدد سطور ثابت.

| المطلوب | PostgreSQL | MySQL 8 | SQL Server |
|---|---|---|---|
| أول 3 بعد الترتيب | `ORDER BY id LIMIT 3` | `ORDER BY id LIMIT 3` | `SELECT TOP (3) id FROM #orders ORDER BY id` |
| سنة التاريخ | `EXTRACT(YEAR FROM d)` | `YEAR(d)` | `YEAR(d)` |
| بداية الشهر | `date_trunc('month',d)::date` | `DATE_SUB(d, INTERVAL (DAYOFMONTH(d)-1) DAY)` | `DATEFROMPARTS(YEAR(d),MONTH(d),1)` |
| إضافة أسبوع | `d + 7` | `DATE_ADD(d,INTERVAL 7 DAY)` | `DATEADD(day,7,d)` |
| الأيام بين تاريخين | `d2 - d1` | `DATEDIFF(d2,d1)` | `DATEDIFF(day,d1,d2)` |
| أول تلات حروف | `LEFT(city,3)` | `LEFT(city,3)` | `LEFT(city,3)` |
| تحويل لنص | `CAST(amount AS text)` | `CAST(amount AS CHAR)` | `CAST(amount AS varchar(32))` |
| طول النص | `CHAR_LENGTH(city)` | `CHAR_LENGTH(city)` | `LEN(city)` بيتجاهل المسافات النهائية |
| فحص الخطة | `EXPLAIN SELECT ...` | `EXPLAIN SELECT ...` | Estimated Execution Plan في SSMS |

لو بتطبّق على ملفات التدريب عمود day نص ثابت التنسيق. اعمل CAST لنوع DATE قبل تمارين التاريخ. في ملفات SQL Server المؤقتة هتلاقي #orders و#customers. لو بتتعلم على SQLite افتح المحاضرة الخاصة بالدالة واستخدم النسخة اللي تحت معمل الدوال والأوامر.

[Home](../README.md)

## Cross-engine workshop

11 worked queries in each file. Use a new training connection for each script.

[PostgreSQL](SQL/postgresql.sql) · [MySQL 8](SQL/mysql8.sql) · [SQL Server](SQL/sql-server.sql)
