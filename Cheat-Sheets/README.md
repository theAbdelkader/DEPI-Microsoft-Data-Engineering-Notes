# Quick reference

[Functions and queries](Functions.md) · [Tools and commands](Tools.md)

## SQL · اختار الأداة من المطلوب

| المطلوب | البداية | راجع |
|---|---|---|
| كل عميل حتى لو مدفعش | LEFT JOIN | شرط الدفع في ON وعد المفتاح اليمين |
| حذف صفوف قبل التجميع | WHERE | NULL محتاج IS NULL |
| شرط على الإجمالي | HAVING | أعمدة GROUP BY بتحدد مستوى الصف |
| أعلى 3 مبالغ مع كل المتعادلين | DENSE_RANK | رتب بالمبلغ فقط ثم فلتر خارجي |
| آخر صف لكل عميل | ROW_NUMBER | وقت تنازلي ثم مفتاح فريد |
| غياب أي تطابق | NOT EXISTS | اربط بمفتاح الصف الخارجي |

## Python · قبل التحليل

```python
assert df.id.is_unique
assert df.id.notna().all()
print(df.isna().sum())
print(df.groupby('status', dropna=False).size())
paid = df.loc[df.status.eq('paid')]
assert paid.amount.notna().all()
print(paid.amount.sum())
```

## قبل ما تعيد Pipeline

| العَرَض | أول حاجة أفحصها |
|---|---|
| أرقام مضاعفة | مفتاح الربط وتعدد الـRows في كل ناحية |
| أرقام ناقصة | فلتر اليمين بعد LEFT JOIN، حدود الفترة، المرفوضات |
| Job نجح والـData قديمة | أحدث event time مقابل ingest time |
| Kafka فيه Lag في جزء واحد | توزيع المفاتيح قبل زيادة المستهلكين |
| Airflow بيكتب تاريخ غلط | Data Interval مقابل ساعة الجهاز |
| Container مش شايفة الـDatabase | اسم الخدمة والمنفذ الداخلي وhealthcheck |

[Home](../README.md)
