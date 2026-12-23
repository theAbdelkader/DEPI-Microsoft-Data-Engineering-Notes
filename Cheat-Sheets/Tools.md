# Tools • quick lookup

لو بتدور على Function بتاعة Python أو NumPy أو Pandas أو SQL ابدأ من [معمل الـ126 مثال](Functions.md). هنا هتلاقي أهم المكونات والأوامر في باقي المسار. في أدوات بتشتغل بمكوّنات من الواجهة وأدوات بتكتب لها أوامر، فمتدورش على اسم Function لكل خطوة.

## MongoDB · mongosh

| محتاج إيه؟ | جرّب | راجع |
|---|---|---|
| تضيف وثيقة | `insertOne(document)` | المفتاح اللي اتسجل في insertedId |
| تشوف وثيقة | `findOne({_id:101})` | عدم وجود تطابق ممكن يرجع null |
| تختار حقول | `find({status:"paid"},{amount:1})` | _id بيظهر افتراضيًا |
| ترتب وتحدد عدد | `sort({amount:-1,_id:1}).limit(3)` | الترتيب الإضافي بيحسم التعادل |
| تغير حالة | `updateOne({_id:101},{$set:{status:"paid"}})` | matchedCount وmodifiedCount ممكن يختلفوا |
| تعد | `countDocuments({status:"paid"})` | عدد الوثائق مش عدد البنود |
| تلخص | `aggregate([...])` | $match يفلتر، $unwind يفرد، $group يلخص، $sort يرتب |
| تفحص شرطين جوه نفس العنصر | `$elemMatch` | اتأكد إن الكمية والصنف من نفس البند |

[الشرح](../Lectures/25-mongodb-documents-and-aggregation/README.md) · [تجربة معزولة](../Lectures/25-mongodb-documents-and-aggregation/practice.js)

## Talend Studio

| المكون | تبدأ بيه إمتى؟ | علامة إنك محتاج تراجع |
|---|---|---|
| tFileInputDelimited | ملف نصي بخانات وفاصل | العنوان داخل كأنه سجل |
| tLogRow | تعرض عينة تدريب من التدفق | متعرضش بيانات حساسة في Logs |
| tMap | ربط واشتقاق حقول وتحديد مخارج | عدد الصفوف زاد بعد Lookup |
| tFilterRow | قواعد قبول بسيطة | مخرج بتستبعده من التقرير اتحسب خطأ |
| tAggregateRow | إجمالي لكل مفتاح | مبلغ نص أو مستوى تجميع غلط |
| tUnite | ضم مسارات بنفس التركيب | نوع أو ترتيب الأعمدة مختلف |
| tUniqRow | فصل تكرارات بالمفاتيح | راجع سياسة اختيار النسخة المعتمدة قبل الحذف |
| tSortRow | ترتيب على أعمدة محددة | ترتيب المبلغ كنص بدل عدد |
| tFileOutputDelimited | كتابة النتيجة لملف | إعادة التشغيل ضافت نفس البيانات تاني |
| tDBInput / tDBOutput | قراءة أو كتابة في Database مدعومة | راجع الاتصال ومفاتيح التحديث والتثبيت |
| tStatCatcher / tLogCatcher | متابعة التشغيل والأخطاء | نجاح التشغيل مش معناه اكتمال المصادر |

[القراءة](../Lectures/41-talend-jobs/README.md) · [الربط](../Lectures/42-talend-mapping/README.md) · [التعافي](../Lectures/43-talend-context-and-recovery/README.md)

## Airflow · مثال TaskFlow على Airflow 2.x

| الاسم | استخدامه |
|---|---|
| @dag | بيجمع وصف مسار التنفيذ وإعداداته |
| @task | بيحط وظيفة Python كمهمة تقدر تربطها بباقي المهام |
| >> | ترتيب واعتماد، من غير نقل بيانات ضمني |
| retries / retry_delay | عدد الإعادات والانتظار بعد الفشل |
| execution_timeout | حد مدة تنفيذ المهمة الواحدة |
| data_interval_start / data_interval_end | حدود الفترة المرتبطة بالتشغيل |
| catchup | سياسة إنشاء التشغيلات للفترات الفائتة عند استخدام جدولة مناسبة |
| XCom | مشاركة مرجع أو قيمة صغيرة بين المهام |
| Sensor | انتظار شرط زي وصول ملف بدل الاعتماد على مرور الوقت بس |

[مثال التدريب](../Lectures/44-airflow-dags/dag_example.py) · [الفترات](../Lectures/45-airflow-intervals-and-xcom/README.md) · [الأعطال](../Lectures/46-pipeline-failures-and-monitoring/README.md)

## Kafka · أسماء من Java client

| الاسم | المعنى اللي تجرب تشرحه |
|---|---|
| send | ابدأ الإرسال وتابع التأكيد أو الخطأ |
| flush | استنى اكتمال عمليات الإرسال السابقة |
| subscribe | اختار الموضوعات للمستهلك |
| poll | اطلب رسايل وعالجها حسب الجزء |
| position | موضع القراءة التالي الحالي |
| committed | التقدم المحفوظ للمجموعة على الجزء |
| commitSync | تثبيت المواضع مع انتظار النتيجة |
| seek | تغيير مكان القراءة لجزء معين عند الحاجة لإعادة محسوبة |
| close | إنهاء استخدام العميل وتحرير موارده |

[التوجيه](../Lectures/51-kafka-fundamentals/README.md) · [المجموعات](../Lectures/52-kafka-consumer-groups/README.md) · [وقت الحدث](../Lectures/53-event-time-and-streaming/README.md)

## Spark · نظري ومعاه مثال اختياري

| المطلوب | الأسماء الأساسية |
|---|---|
| تجهيز جلسة | SparkSession.builder وgetOrCreate وstop |
| اختيار وتعديل | select وfilter وwithColumn وalias |
| حسابات | groupBy وagg وsum وavg وcount |
| دمج | join وunionByName مع مراجعة معنى المفاتيح |
| ترتيب | orderBy وlimit مع ترتيب يحسم التعادل |
| فهم التنفيذ | explain وshow وcount |
| تكرار الاستخدام | cache وunpersist بعد قياس الفايدة |
| توزيع الأجزاء | repartition لإعادة التوزيع وcoalesce لتقليل الأجزاء لما يناسب |
| تجميع محلي | collect بيرجع كل النتيجة للـDriver فخليها صغيرة |

[الـArchitecture](../Lectures/48-spark-architecture/README.md) · [تجربة محلية](../Lectures/49-spark-execution-and-tuning/optional.py)

## Azure · اختيارات تصميم على الورق

| عايز تعمل إيه؟ | ابدأ منين؟ |
|---|---|
| فصل وإدارة | Tenant ثم Subscription ثم Resource Group وResource |
| تخزين | Blob وADLS Gen2 مع فهم فئة التخزين ومدة الاسترجاع |
| إعداد اتصال ونقل | Linked Service وDataset وCopy Activity وIntegration Runtime |
| اختيار مسار يومي | pipeline().parameters وconcat وformatDateTime |
| قرارات وتشغيل | Get Metadata وIf Condition وForEach وFail |
| SQL على ملفات | Serverless SQL مع OPENROWSET في السيناريو المناسب |
| تحليل موزع | Dedicated SQL Pool أو Spark حسب طبيعة الحمل |
| استقبال ومعالجة أحداث | Event Hubs وStream Analytics |
| إدارة الوصول | Managed Identity وRBAC مع مراجعة النطاق |

[بداية Azure](../Lectures/54-azure-resource-model/README.md) · [ADF](../Lectures/56-azure-data-factory/README.md) · [Synapse](../Lectures/57-synapse-analytics/README.md)

## Git & Docker

| أمر | قبل ما تكتبه |
|---|---|
| `git status --short --branch` | اتأكد من الفرع والمسار |
| `git diff` | راجع اللي اتغير ولسه مش متجهز |
| `git diff --cached` | راجع النسخة اللي هتدخل في Commit عادي |
| `git log -1 --stat` | اعرف آخر تعديل لمس إيه |
| `git switch -c exercise/demo` | فرع محلي للتجربة، راجع إن نقطة البداية صح |
| `docker build -t depi-total:lab .` | من فولدر 61، النقطة هي مكان ملفات البناء |
| `docker run --rm depi-total:lab` | شغّل العينة وتوقع 280 |
| `docker compose config --services` | من فولدر 62 بعد إعداد متغير التدريب |
| `docker compose ps -a` | راجع كل الخدمات حتى اللي خلصت |
| `docker compose logs --tail 30 report` | راجع آخر ناتج للتقرير من غير نشر سجلات خاصة |

[Git](../Lectures/60-git-and-collaboration/README.md) · [Docker](../Lectures/61-docker-images-and-containers/README.md) · [Compose](../Lectures/62-docker-compose-and-networking/README.md) · [الاختبارات](../Lectures/63-ci-and-deployment/README.md)

[Back to notes](../README.md)
