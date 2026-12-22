# Open the repository

افتح المجلد اللي فيه README.md في VS Code. للقراءة استخدم Ctrl+Shift+V أو افتح الملفات مباشرة على GitHub. كل مجموعة جلسات ليها Quiz، وكل Assignment بيجمع شغل كذا جلسة. أمثلة الـData كلها صناعية.

## Python · PowerShell

الأمثلة اتجربت محليًا على Python 3.12. من جذر الريبو نفّذ الأوامر دي لو عندك النسخة دي على Windows.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe tools\check.py
```

على Linux أو macOS استخدم `python3 -m venv .venv` وبعدها `.venv/bin/python` بدل المسار بتاع Windows. اختار Interpreter بتاع .venv في VS Code قبل التشغيل الفردي. ملفات Notebook في 31 و35 اختيارية وتحتاج Jupyter kernel لو هتعيد تشغيلها. ملفات practice.py بتعمل نفس التجربة.

## Databases

- PostgreSQL في جلسات 14–24. جلسات 15–21 فيها كمان نسخ MySQL 8 وSQL Server. افتح اتصال جديد لكل ملف داخل Database تدريب فاضية وشغّل سكربت واحد من أوله. في SSMS أسماء الـTables المؤقتة بتبدأ بـ#.
- الجلسة 25 تحتاج mongosh وMongoDB محلية للتجربة.
- الاتصال في مثال Python 37 بيستخدم SQLite في الـMemory عشان تقدر تجرب إعادة التحميل من غير تثبيت خادم.
- أمثلة Docker من فولدر كل محاضرة بعد تشغيل Docker Desktop بوضع Linux containers. مثال Compose بيستخدم Volume مستقل.

## Scope

Talend خطوات تصميم وتجارب من الواجهة. Airflow مثال DAG اختياري لـ2.x. مثال Kafka محاكاة محلية لفكرة تكرار الرسالة. Spark نظري ومعاه مثال واحد اختياري. Azure تمارين تصميم من غير إنشاء موارد أو تكلفة سحابية.

[Session index](README.md) · [Verification](CHECKS.md)
