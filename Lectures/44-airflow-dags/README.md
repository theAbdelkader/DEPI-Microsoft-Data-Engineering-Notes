# 44 · Airflow DAGs

Data Pipelines　/　[← 43](../../Lectures/43-talend-context-and-recovery/README.md) · [All sessions](../../README.md) · [45 →](../../Lectures/45-airflow-intervals-and-xcom/README.md)

## إيه الفرق بين إن المهمة تشتغل الساعة 2 وإنها تستنى المصدر؟

Scheduling بيحدد الميعاد وOrchestration بينظم الاعتماديات. الـDAG رسم موجه مفيهوش دورات. Task وحدة تنفيذ وOperator وصف شغلها. Scheduler بيحدد الجاهز وExecutor بينظم التنفيذ والـWorkers بتشغّل المهام حسب الإعداد.

## Find the critical path

لو سحب الـOrders بياخد 8 دقايق وفحصه 2، وسحب العملاء 5 وفحصه 3، يبقى أول مسار 10 والتاني 8. لو الـMerge محتاج 4 والنشر دقيقة، تشغيل كل حاجة ورا بعض ياخد 23 دقيقة. بالتوازي أسرع نهاية متوقعة 15 لو الموارد كفاية.

الـMerge هيفضل مستني الأطول. لو سرعت سحب العملاء دقيقتين بس، الناتج النهائي مش هيتقدم لأن مسار الـOrders هو اللي محدد النهاية. ده معنى Critical Path. قارن الزمن النظري بوقت الانتظار الفعلي في Queue.

في المثال البرمجي هتلاقي استدعاء customers وpayments جوه بناء الرسم. Airflow بيسجل علاقة بين الـTasks، التنفيذ الحقيقي بيحصل مع الـRun. متعملش اتصال بالمصدر أو قراءة ملف ضخم أعلى الـDAG لأن مرحلة قراءة التعريف ممكن تتكرر كتير.

### Worked example

اسحب العملاء والطلبات بالتوازي. مينفعش تنشر تقرير المدن إلا لما الاتنين يخلصوا ويتراجعوا. Sensor مناسب لانتظار إشارة جاهزية بحد زمني. خلي شغل السحب داخل المهمة.

```mermaid
flowchart TD
    A[Orders] --> B[Validate orders]
    C[Customers] --> D[Validate customers]
    B --> E[Merge]
    D --> E
    E --> F[Reconcile]
    F --> G[Publish]
```

ملف الـDAG مثال اختياري لبيئة Airflow 2.x مجهزة. حطه في مجلد dags التجريبي وابدأ orders_training يدويًا. المصدرين مصغرين داخل الكود لتوضيح الاعتماديات من غير خدمات خارجية. النتيجة Cairo=200 وGiza=80 في سجل publish. في الشغل الفعلي مرّر مسارات للData الكبيرة.

### Lab files

[dag_example.py](dag_example.py)

```python
# Optional Airflow 2.x illustration, simulated input. No external connections.
from datetime import datetime, timezone
from airflow.decorators import dag, task

@dag(schedule_interval=None, start_date=datetime(2025,1,1,tzinfo=timezone.utc), catchup=False)
def orders_training():
    @task
    def customers():
        return {'1':'Cairo','2':'Giza'}

    @task
    def payments():
        return [['1',120],['2',80],['1',80]]

    @task
    def reconcile(reference, rows):
        totals = {}
        for key, amount in rows:
            city = reference[key]
            totals[city] = totals.get(city,0)+amount
        if sum(totals.values()) != 280:
            raise ValueError('total mismatch')
        return totals

    @task
    def publish(totals):
        print(totals)

    publish(reconcile(customers(), payments()))

training_dag = orders_training()
```

### Try it yourself

ارسم DAG فيه مصدرين والتحقق من كل واحد ثم دمج ونشر. فين التوازي؟

<details>
<summary>Show walkthrough</summary>

اسحب العملاء ثم افحصهم بالتوازي مع سحب وفحص الطلبات. الدمج يعتمد على الفحصين، ثم فحص الناتج ثم نشره.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 11](../../Quizzes/11.md) · [Module assignment · 07](../../Assignments/07.md)

[← 43](../../Lectures/43-talend-context-and-recovery/README.md) · [All sessions](../../README.md) · [45 →](../../Lectures/45-airflow-intervals-and-xcom/README.md)
