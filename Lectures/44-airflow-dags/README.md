# 44 · Airflow DAGs

Data Pipelines　/　[← 43](../../Lectures/43-talend-context-and-recovery/README.md) · [All sessions](../../README.md) · [45 →](../../Lectures/45-airflow-intervals-and-xcom/README.md)

## إيه الفرق بين إن المهمة تشتغل الساعة 2 وإنها تستنى المصدر؟

Scheduling بيحدد الميعاد وOrchestration بينظم الاعتماديات. الـDAG رسم موجه مفيهوش دورات. Task وحدة تنفيذ وOperator وصف شغلها. Scheduler بيحدد الجاهز وExecutor بينظم التنفيذ والـWorkers بتشغّل المهام حسب الإعداد.

## What exists before a DAG starts?

تعالى ناخد حاجة كنا بنعملها بإيدينا. أفتح فولدر ألاقي ملف العملاء وصل. أستنى ملف الطلبات. أشغّل Python ينضف الاتنين وبعدها SQL يطلع الإيراد. لو جيت بكرة ونسيت أستنى ملف العملاء، التقرير ممكن يطلع بمناطق قديمة. عشان أحوّل الخطوات دي لـWorkflow هكتب لكل خطوة إيه المدخل اللي بتثق فيه، وإيه العلامة اللي تقول إنها خلصت، وإيه اللي مينفعش يبدأ قبلها.

في Airflow الـDAG تعريف للشغل. أول ما ييجي وقت التنفيذ بيتعمل DAG Run للفترة أو للتشغيل اليدوي. جوه كل Run كل Task ليها Task Instance. ليه يهمني الفرق؟ عشان ممكن نفس الـTask اللي اسمها extract_orders تكون ناجحة ليوم الأحد وفاشلة للاتنين ولسه مستنية ملف التلات. لو حد قالك «الـTask وقعت» أول سؤال أنهي Run وأنهي محاولة.

### Imagine the scheduler making decisions

افترض إن عندك أربع Tasks. قراءة الطلبات وقراءة العملاء، بعدها reconcile، بعدها publish. أول اتنين مفيش بينهم سهم، فالاتنين مؤهلين يشتغلوا لما الـRun تبدأ لو باقي الشروط متحققة. ده مش معناه إنهم لازم يبدأوا في نفس الثانية. فيه سعة تنفيذ وموارد وحدود استخدام للخدمات.

| Time | Orders | Customers | Reconcile | Publish |
|---|---|---|---|---|
| 02:00 | running | running | waiting | waiting |
| 02:02 | running | success | waiting | waiting |
| 02:05 | retry pending | success | waiting | waiting |
| 02:10 | running | success | waiting | waiting |
| 02:12 | success | success | running | waiting |
| 02:13 | success | success | success | running |

الجدول وصف مبسط للموقف، مش كل كلمة فيه اسم State حرفي في الواجهة. الهدف تلاحظ إننا مرجعناش نقرأ العملاء لما سحب الطلبات فشل. ده مكسب تقسيم الشغل. لكن لو ملف العملاء اتكتب في فولدر مؤقت على Worker اختفت قبل الـRetry، الـTask الخضرا مش هتضمن إن ناتجها لسه متاح.

### Pass a reference instead of a file

في المثال البرمجي آخر الصفحة الـData صغيرة جدًا. في شغل فعلي خلّي المهمة اللي بتسحب مليون Row تكتبهم في مسار معروف للمحاولة، وترجع حاجة صغيرة تقول للخطوة اللي بعدها تقرأ منين.

```json
{
  "partition": "2026-01-01",
  "uri": "shared/orders/2026-01-01/run_018/orders.parquet",
  "row_count": 1000000,
  "complete": true
}
```

الـuri هنا توضيحي. المهم إنه يبقى قابل للوصول من الـWorkers المحتاجة تقراه. لو الملف لسه بيتكتب متعلنش complete. عايز اللي يبدأ بعدك يلاقي نسخة جاهزة وثابتة، مش ملف بيزيد وهو بيقراه.

### Keep notification separate

فكر في خطوة تنبيه الفريق. محتاجها تشتغل لو حصل فشل كمان، إنما خطوة publish مش مسموح لها تشتغل لو reconcile فشلت. لو خلطت الاتنين جوا نفس Task ممكن عطل شبكة أثناء إرسال الإيميل يخليك تعيد نشر التقرير. افصل الأثرين وراجع الـTrigger Rules وحالة الـRun النهائية في سيناريو الفشل. اختبرها بأنك تشيل عميل من المرجع التجريبي وتتأكد إن المبيعات الناقصة موصلتش للمستخدم.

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

ملف الـDAG مثال اختياري لبيئة Airflow 2.x مجهزة. حطه في مجلد dags التجريبي وابدأ orders_training يدويًا. المصدرين مصغرين داخل الكود لتوضيح الاعتماديات من غير خدمات خارجية. النتيجة Cairo=200 وGiza=80 في سجل publish. في الشغل الفعلي مرّر مسارات للـData الكبيرة.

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
