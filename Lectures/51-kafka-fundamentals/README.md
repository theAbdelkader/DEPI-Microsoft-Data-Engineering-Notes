# 51 · Kafka Fundamentals

Big Data Processing　/　[← 50](../../Lectures/50-file-formats-and-lake-tables/README.md) · [All sessions](../../README.md) · [52 →](../../Lectures/52-kafka-consumer-groups/README.md)

## لما طلب يتدفع، إزاي المخزن وفريق التقارير يستقبلوا نفس الحدث؟

Producer بيكتب Event في Topic. الـTopic متقسم Partitions موزعة على Brokers. داخل كل جزء فيه ترتيب وOffset محلي. استخدم order_id كمفتاح لتوجيه أحداث نفس الطلب لنفس الجزء مع ثبات التقسيم وسياسة التوجيه.

## An event is a fact

حدث PaymentCaptured بيوصف حاجة حصلت. لو طلب واحد اتدفع على مرتين هيبقى عندي event_id مختلف لكل دفعة لكن نفس order_id. لو استخدمت order_id عشان أشيل التكرار هضيّع دفعة حقيقية. لو استخدمت event_id للتوزيع ممكن أحداث نفس الطلب تروح أجزاء مختلفة.

اكتب 3 رسائل على ورقة. E1 للطلب 7 بقيمة 60، E2 لنفس الطلب بقيمة 40، وإعادة E1 بقيمة 60. الإجمالي الصح 100. الجمع من غير Dedup يطلع 160، واختيار أول event لكل طلب يطلع 60. المفتاحين بيحلوا مشكلتين مختلفتين.

ترتيب الـPartition بيوصف ترتيب الكتابة فيها. مش شرط يبقى نفس ترتيب وقوع الأحداث لو Sender اتأخر. لو مهم تعرف أنهي حالة أحدث استخدم رقم تسلسلي من المصدر واتعامل مع الفجوات. احتفظ بوقت الحدث مع وقت الاستلام.

### Worked example

خلي المخزون والتحليلات في مجموعتين مستقلتين. كل مجموعة لها تقدمها الخاص. Retention بيحدد بقاء السجل حسب الإعدادات، وقراءة مستهلك مش معناها حذف فوري.

```mermaid
flowchart TD
    A[Producer] --> B[Partition 0]
    A --> C[Partition 1]
    B --> D[Inventory worker]
    C --> D
    B --> E[Analytics worker A]
    C --> F[Analytics worker B]
```

### Try it yourself

صمّم رسالة دفع قابلة لإعادة القراءة وحدد مفتاح التوزيع والتكرار.

<details>
<summary>Show walkthrough</summary>

استخدم order_id للتوزيع وevent_id فريد لإزالة التكرار. ضيف event_time وamount وcurrency وversion. خلي مجموعتي الاستهلاك مستقلتين.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 13](../../Quizzes/13.md) · [Module assignment · 08](../../Assignments/08.md)

[← 50](../../Lectures/50-file-formats-and-lake-tables/README.md) · [All sessions](../../README.md) · [52 →](../../Lectures/52-kafka-consumer-groups/README.md)
