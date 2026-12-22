# Backfill review

```mermaid
flowchart TD
 A[Replay raw events] --> B[Deduplicate by event ID]
 B --> C[Rebuild Jan 03]
 C --> D{Check keys and amount}
 D -->|Pass| E[Replace day atomically]
 D -->|Fail| F[Keep previous report]
 E --> G[Store checkpoint]
```

order_id لوحده مش كفاية لو الطلب له دفعات متعددة. افترض event_id ثابت للدفع، افصل أي تعارض على نفس المفتاح، وأعد حساب اليوم كامل من سجل موثوق. متضيفش 80 فوق ناتج سابق مجهول.

1. أول تشغيل يظهر حدث 105 مرة واحدة وإجمالي يوم 3 يساوي 80.
2. بعد فشل بين النشر ونقطة التقدم، الإعادة تكتب نفس يوم 3 بقيمة 80.
3. مفاتيح يوم 1 تفضل 101 و102 والإجمالي 200. اختبار على المجموع فقط مش كفاية.

لو فحص ما بعد النشر كشف اختلاف، وقّف تقدم الدفعة واسترجع نسخة اليوم المحفوظة ثم حقق في السبب.
