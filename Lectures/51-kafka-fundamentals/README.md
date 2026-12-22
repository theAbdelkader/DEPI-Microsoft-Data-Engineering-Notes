# 51 · Kafka Fundamentals

Big Data Processing　/　[← 50](../../Lectures/50-file-formats-and-lake-tables/README.md) · [All sessions](../../README.md) · [52 →](../../Lectures/52-kafka-consumer-groups/README.md)

## لما طلب يتدفع، إزاي المخزن وفريق التقارير يستقبلوا نفس الحدث؟

Producer بيكتب Event في Topic. الـTopic متقسم Partitions موزعة على Brokers. داخل كل جزء فيه ترتيب وOffset محلي. استخدم order_id كمفتاح لتوجيه أحداث نفس الطلب لنفس الجزء مع ثبات التقسيم وسياسة التوجيه.

### مثال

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

### جرّب بنفسك

صمّم رسالة دفع قابلة لإعادة القراءة وحدد مفتاح التوزيع والتكرار.

[Quiz 51](../../Quizzes/51.md) · [Assignment 51](../../Assignments/51.md) · [Lab setup](../../START.md)

[← 50](../../Lectures/50-file-formats-and-lake-tables/README.md) · [All sessions](../../README.md) · [52 →](../../Lectures/52-kafka-consumer-groups/README.md)
