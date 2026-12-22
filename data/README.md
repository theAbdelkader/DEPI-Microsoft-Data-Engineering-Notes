# The five orders

بيانات صناعية للتدريب. كل صف في [orders.csv](orders.csv) طلب واحد، وكل صف في [customers.csv](customers.csv) عميل واحد. كل المبالغ بنفس وحدة العملة. اليوم بتوقيت موحد، ومفيش خصم شحن أو استردادات في المثال.

| Field | Definition |
|---|---|
| id | Unique integer within each table |
| customer_id | References customers.id |
| amount | Order value in whole units. Blank means unknown |
| status | paid, pending, cancelled |
| day | YYYY-MM-DD |

| Check | Expected |
|---|---|
| Paid IDs | 101, 102, 105 |
| Paid sum | 120 + 80 + 80 = 280 |
| Paid mean | 280 / 3 ≈ 93.33 |
| All known amounts | 320 including cancelled |
| Missing amount | 104, pending |
| Customers without paid orders | 3, 4 |

في الأسئلة اللي فيها وقت أو شحن أو عملة مختلفة، المدخلات مكتوبة في نص السؤال. أي تغيير للتجربة اعمله في نسخة.
