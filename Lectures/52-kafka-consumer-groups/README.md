# 52 · Kafka Consumer Groups

Big Data Processing　/　[← 51](../../Lectures/51-kafka-fundamentals/README.md) · [All sessions](../../README.md) · [53 →](../../Lectures/53-event-time-and-streaming/README.md)

## عندي 3 Partitions و5 Consumers في نفس المجموعة. كام واحد هيشتغل؟

في مجموعة تقليدية كل Partition له مستهلك واحد في اللحظة نفسها. يبقى أقصى عدد بيستقبل بيانات 3. Rebalance بيعيد توزيع الأجزاء عند تغير الأعضاء. Replication بتحتفظ بنسخ على Brokers تانية لتحمّل أعطال.

### مثال

لو عالجت offset 19 فالرقم اللي بتحفظه عادة هو 20 كالموضع التالي. لو نهاية الجزء التالية 27، يبقى Lag بالفرق 7 مواضع. متفترضش إن ده عدد ثواني التأخير.

### ملفات التطبيق

[practice.py](practice.py)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
next offset 19 total 120
next offset 20 total 200
next offset 20 total 200
```

### جرّب بنفسك

وزّع 6 أجزاء على مستهلكين بالتساوي ثم ضيف مستهلك تالت. وضح أثر الإعادة.

[Quiz 52](../../Quizzes/52.md) · [Assignment 52](../../Assignments/52.md) · [Lab setup](../../START.md)

[← 51](../../Lectures/51-kafka-fundamentals/README.md) · [All sessions](../../README.md) · [53 →](../../Lectures/53-event-time-and-streaming/README.md)
