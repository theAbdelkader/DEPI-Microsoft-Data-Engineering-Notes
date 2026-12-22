# 52 · Kafka Consumer Groups

Big Data Processing　/　[← 51](../../Lectures/51-kafka-fundamentals/README.md) · [All sessions](../../README.md) · [53 →](../../Lectures/53-event-time-and-streaming/README.md)

## عندي 3 Partitions و5 Consumers في نفس المجموعة. كام واحد هيشتغل؟

في مجموعة تقليدية كل Partition له مستهلك واحد في اللحظة نفسها. يبقى أقصى عدد بيستقبل Data 3. Rebalance بيعيد توزيع الأجزاء عند تغير الأعضاء. Replication بتحتفظ بنسخ على Brokers تانية لتحمّل أعطال.

## Track the next offset

عندي Group واحدة بتقرأ من جزئين. P0 خلصت 0 و1 و2، وP1 خلصت 0 و1 بس. الحالة اللي هتتخزن للاستئناف هي P0=3 وP1=2. لو حصل Rebalance المستهلك الجديد يقرأ تقدم كل جزء مستقل.

افرض بتعالج Events بالتوازي جوه نفس الجزء. 10 خلص و11 لسه شغال و12 خلص. لو حفظت 13 دلوقتي ووقعت، عند الاستئناف هتفقد 11. حافظ على أول موضع لسه متأكدتش من إتمامه حتى لو فيه شغل بعده خلص.

لو التخزين الخارجي منفصل عن Kafka، خلي كتابة النتيجة وتسجيل event_id في Transaction واحدة عند الوجهة لو متاح. لما توصلك نفس الرسالة بعد العطل، تقدر تتأكد إنها اتطبقت قبل كده بدل ما تكرر أثرها.

### Worked example

لو عالجت offset 19 فالرقم اللي بتحفظه عادة هو 20 كالموضع التالي. لو نهاية الجزء التالية 27، يبقى Lag بالفرق 7 مواضع. متفترضش إن ده عدد ثواني التأخير.

### Lab files

[practice.py](practice.py)

```python
# In-memory illustration, not a Kafka client.
events = [(18,'A',120),(19,'B',80),(19,'B',80)]
ledger = {}
for offset, event_id, amount in events:
    ledger.setdefault(event_id,amount)
    print('next offset',offset+1,'total',sum(ledger.values()))
assert sum(ledger.values())==200
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
next offset 19 total 120
next offset 20 total 200
next offset 20 total 200
```

### Try it yourself

وزّع 6 أجزاء على مستهلكين بالتساوي ثم ضيف مستهلك تالت. وضح أثر الإعادة.

<details>
<summary>Show walkthrough</summary>

3 لكل واحد ثم 2 لكل واحد لو التوزيع متوازن. ممكن يحصل توقف قصير وإعادة لآخر رسائل لم يُحفظ تقدمها.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 13](../../Quizzes/13.md) · [Module assignment · 08](../../Assignments/08.md)

[← 51](../../Lectures/51-kafka-fundamentals/README.md) · [All sessions](../../README.md) · [53 →](../../Lectures/53-event-time-and-streaming/README.md)
