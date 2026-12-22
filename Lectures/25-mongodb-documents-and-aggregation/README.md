# 25 · MongoDB Documents and Aggregation

SQL and Database Management　/　[← 24](../../Lectures/24-views-and-database-logic/README.md) · [All sessions](../../README.md) · [26 →](../../Lectures/26-warehouse-architecture/README.md)

## إمتى أخزن عناصر الطلب جوه الطلب نفسه؟

MongoDB بيخزن Documents في Collections بصيغة BSON. الـDocument فيه حقول ومصفوفات وكائنات متداخلة. Embedding مناسب لتفاصيل محدودة بتتقري مع بعض. Reference مناسب لكيان مشترك بيتغير أو قائمة بتنمو بلا حد.

في Aggregation Pipeline كل مرحلة بتستقبل ناتج السابقة. `$match` فلتر، `$unwind` بيطلع صف لكل عنصر، `$group` بيجمع و`$project` بيحدد شكل الناتج. مكان الفلتر يفرق في المعنى وحجم الشغل.

### مثال

الطلب يحتوي items ومبلغ البيع وقت الشراء، ويشير للعميل بـcustomer_id. استخدم insertOne ثم find ثم updateOne ثم deleteOne لتجربة CRUD على قاعدة تدريب مستقلة. نوع المفتاح مهم، النص 101 مختلف عن الرقم.

طلب 101 قيمته 120 وفيه سطرين. بعد الفك مبلغ الطلب اتكرر مرتين. اجمع qty × price للسطور أو اجمع مبلغ الطلب قبل الفك. الـIndex يخدم بحث، Replication للنسخ وSharding لتوزيع البيانات.

### ملفات التطبيق

[practice.js](practice.js)

شغّل `mongosh --file practice.js` على بيئة تدريب محلية. السكربت بيعمل collection باسم عشوائي وبيشيلها في الآخر.

### جرّب بنفسك

صمّم Document لطلب فيه منتجين ووضح إيه اللي هتفصله. احسب إيراد A فقط من مثال الطلب 101 بمنتجين A بسعر 50 وكمية 2 وB بسعر 20 وكمية 1 ووضح تأثير الكمية.

[Quiz 25](../../Quizzes/25.md) · [Assignment 25](../../Assignments/25.md) · [Lab setup](../../START.md)

[← 24](../../Lectures/24-views-and-database-logic/README.md) · [All sessions](../../README.md) · [26 →](../../Lectures/26-warehouse-architecture/README.md)
