# 25 · MongoDB Documents and Aggregation

SQL and Database Management　/　[← 24](../../Lectures/24-views-and-database-logic/README.md) · [All sessions](../../README.md) · [26 →](../../Lectures/26-warehouse-architecture/README.md)

## إمتى أخزن عناصر الطلب جوه الطلب نفسه؟

MongoDB بيخزن Documents في Collections بصيغة BSON. الـDocument فيه حقول وArrays وكائنات متداخلة. Embedding مناسب لتفاصيل محدودة بتتقري مع بعض. Reference مناسب لكيان مشترك بيتغير أو قائمة بتنمو بلا حد.

في Aggregation Pipeline كل مرحلة بتستقبل ناتج السابقة. `$match` فلتر، `$unwind` بيطلع صف لكل عنصر، `$group` بيجمع و`$project` بيحدد شكل الناتج. مكان الفلتر يفرق في المعنى وحجم الشغل.

## Read the shape after every stage

خلّينا ناخد نفس فكرة الـOrder ونكتبها كـDocument. هتلاحظ إن الأقواس المربعة هي اللي بتحدد إن الـItems مجموعة عناصر. لما تسأل «كام منتج اتباع؟» لازم تحدد هل عايز عدد الأنواع ولا عدد القطع ولا عدد الطلبات اللي فيها النوع ده. التلاتة ممكن يطلعوا نتايج مختلفة حتى لو عندك Document واحدة.

```json
{
  "_id": 101,
  "customer_id": 1,
  "items": [
    {"sku":"A", "qty":2, "price":50},
    {"sku":"B", "qty":1, "price":20}
  ]
}
```

أول مرحلة match تقدر تختار الطلبات اللي جواها A. الـDocument اللي فوق هتعدّي كلها، بما فيها B. لو حطيت unwind بعد الاختيار هتلاقي B ظهرت تاني في الحساب. ده مش معناه إن أول فلتر فشل. أول فلتر كان بيختار طلبات، وبعد الفك السؤال بقى عن بنود.

```javascript
db.orders.aggregate([
  {$match: {"items.sku": "A"}},
  {$unwind: "$items"},
  {$match: {"items.sku": "A"}},
  {$group: {
    _id: "$items.sku",
    units: {$sum: "$items.qty"},
    revenue: {$sum: {$multiply: ["$items.qty", "$items.price"]}}
  }}
])
```

الكود ده بيفترض إنك حطيت المستند في orders في Database تجريبية. لو عايز مثال يجهّز نفسه شغّل practice.js اللي تحت. النتيجة هنا هتكون A بكمية 2 وإيراد 100. لو شلت الـmatch التانية، هيظهر B بإيراد 20. لو بدلت جمع الكمية بجمع الرقم 1، هتعد السطور وهتقول إن A اتباع منه واحد.

### What if an order has no items?

الـunwind العادية هتستبعد المستند اللي فيه Array فاضية. في تقرير بيع المنتجات ده ممكن يكون المطلوب. لو بتعمل Audit للطلبات اللي ناقصها تفاصيل، هتحتاج تحتفظ بيها باستخدام preserveNullAndEmptyArrays أو تسأل عنها في مسار منفصل. راجع عدد المستندات الأصلية ومفاتيحها قبل وبعد الفك.

البند اللي جواه سعر البيع مهم لسبب تاني. لو السعر الحالي في الكتالوج زاد من 50 لـ65، إعادة بناء تقرير تاريخي باستخدام السعر الحالي هتزود إيراد A من 100 لـ130 من غير ما يدخل جنيه جديد. اسأل نفسك كل معلومة جوا الـDocument لازم تفضل ثابتة بتاريخ البيع ولا لازم تشاور على أحدث نسخة من مرجع؟

## Model for the read

لو أكتر شاشة عندي بتفتح Order بكل الـItems بتاعته، وجود الـItems جوه نفس الـDocument بيوفّر رحلة قراءة إضافية. بس لو هحط كل تاريخ طلبات العميل جوه ملفه، الـArray ممكن تكبر باستمرار. هنا أفضل كل Order يبقى Document مستقل ويشاور للعميل.

افرض items فيها A بسعر 50 وqty=2 وB بسعر 20 وqty=1. أول ما أعمل unwind هيطلع اتنين Documents بنفس order id. قبل ما أعمل group لازم أحدد هل أنا عايز عدد السطور، عدد القطع ولا عدد الطلبات. هنا عندي 2 و3 و1 بالترتيب.

لو عايز Order فيه نفس الـItem رقم A وكميته أكبر من 1 استخدم `$elemMatch`. شرطين منفصلين على حقول الـArray ممكن كل واحد فيهم يطابق عنصر مختلف. الـAggregation بيقرأ ويحوّل شكل النتيجة، وupdateOne بيغيّر المستند المخزّن فعلًا.

### Worked example

الطلب يحتوي items ومبلغ البيع وقت الشراء، ويشير للعميل بـcustomer_id. استخدم insertOne ثم find ثم updateOne ثم deleteOne لتجربة CRUD على Database تدريب مستقلة. نوع المفتاح مهم، النص 101 مختلف عن الرقم.

طلب 101 قيمته 120 وفيه سطرين. بعد الفك مبلغ الطلب اتكرر مرتين. اجمع qty × price للسطور أو اجمع مبلغ الطلب قبل الفك. الـIndex يخدم بحث، Replication للنسخ وSharding لتوزيع الـData.

### Lab files

[practice.js](practice.js)

شغّل `mongosh --file practice.js` على بيئة تدريب محلية. السكربت بيعمل collection باسم عشوائي وبيشيلها في الآخر.

```javascript
// mongosh: isolated random collection in a training database
const t = db.getSiblingDB("depi_practice").getCollection("lab_" + new ObjectId().toHexString());
t.insertOne({_id:101,customer_id:1,amount:120,items:[
  {sku:"A",qty:2,price:50},{sku:"B",qty:1,price:20}
]});
printjson(t.findOne({_id:101}));
t.updateOne({_id:101},{$set:{status:"paid"}});
printjson(t.aggregate([
  {$match:{status:"paid"}},
  {$unwind:"$items"},
  {$group:{_id:"$items.sku",sales:{$sum:{$multiply:["$items.qty","$items.price"]}}}},
  {$sort:{_id:1}}
]).toArray()); // A 100, B 20
t.deleteOne({_id:101});
t.drop(); // remove only this run's temporary collection
```

### Try it yourself

صمّم Document لطلب فيه منتجين ووضح إيه اللي هتفصله. احسب إيراد A فقط من مثال الطلب 101 بمنتجين A بسعر 50 وكمية 2 وB بسعر 20 وكمية 1 ووضح تأثير الكمية.

<details>
<summary>Show walkthrough</summary>

{_id:101,customer_id:1,items:[{sku:'A',qty:2,price:50},{sku:'B',qty:1,price:20}]}. افصل ملف العميل وسجل التتبع الطويل. قيمة الطلب 120. بعد unwind فلتر A واضرب 2 في 50 ثم group حسب sku. النتيجة 100. الجمع المباشر للسعر يدي 50 بس.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 06](../../Quizzes/06.md) · [Module assignment · 04](../../Assignments/04.md)

[← 24](../../Lectures/24-views-and-database-logic/README.md) · [All sessions](../../README.md) · [26 →](../../Lectures/26-warehouse-architecture/README.md)
