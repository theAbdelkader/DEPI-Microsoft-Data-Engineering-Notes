# 62 · Docker Compose and Networking

Deployment and DevOps　/　[← 61](../../Lectures/61-docker-images-and-containers/README.md) · [All sessions](../../README.md) · [63 →](../../Lectures/63-ci-and-deployment/README.md)

## ليه localhost مش بيوصلني لالـDatabase من جوه Container تانية؟

كل خدمة ليها سياق شبكة مستقل افتراضيًا. Compose بيعرّف Services وNetworks وVolumes. على الشبكة المشتركة استخدم اسم الخدمة ومنفذها الداخلي. نشر منفذ للمضيف مسألة منفصلة.

## Debug a connection in the right order

أول مرة أشغل Postgres في Container وبرنامج تاني في Container منفصلة، ممكن أفتكر إن localhost معناها اللابتوب نفسه من أي مكان. من جوه حاوية report، localhost معناها نفس البيئة اللي بتشغّل report. لو Postgres موجودة في خدمة db، استخدم اسم الخدمة على الشبكة المشتركة. لو كتبت اسم غلط، تغيير الباسورد عشر مرات مش هيحل مشكلة الوصول.

اقرأ رسالة الخطأ كإنها بتقولك وصلت لأنهي مرحلة. لو اسم الخدمة مش بيتحل لعنوان، راجع الاسم والشبكة. لو الاتصال مرفوض، شوف هل العملية مستمعة على البورت ده وهل بدأت تستقبل اتصالات. لو وصلت لرسالة فشل تسجيل الدخول، يبقى قدرت تتكلم مع سيرفر ومحتاج تراجع الهوية والإعدادات. لو ظهرت relation does not exist، انت غالبًا دخلت الـDatabase بالفعل بس مش شايف الـTable المطلوبة.

### Follow the first and second startup

في أول تشغيل الـVolume فاضية. الصورة بتجهّز الـDatabase وتشغّل init.sql في مرحلة التهيئة. بعدها الـhealthcheck يتأكد إن الخدمة قابلة للاتصال والـreport تقرأ النتيجة. في التشغيل التاني الـVolume فيها الحالة اللي اتعملت قبل كده. متتوقعش إن init.sql تتنفذ من أولها كل مرة.

| Change before restart | What to expect |
|---|---|
| Change the reporting query | Recreated report runs the new query |
| Edit init.sql only | Existing database keeps its previous rows |
| Generate a different client password | Login may fail against the existing volume |
| Stop containers and keep the named volume | Data remains available for the next run |

### Inspect before changing anything

```powershell
docker compose ps -a
docker compose logs --tail 30 db
docker compose logs --tail 30 report
```

ابدأ بالحالة وبعدين اقرأ الـLogs بالترتيب. لو report خرجت بكود نجاح بعد طباعة صف النتيجة، المهمة خلصت طبيعي. لو db بتعيد التشغيل باستمرار، اعرف السبب من أول Error واضح. مسح الـVolume ممكن يخلي التجربة تبدأ من أولها بس هيمسح الحالة اللي بتحاول تفهمها. لو عايز تجرب من الصفر استخدم مشروع تدريب معزول باسم تاني وبيانات صناعية.

الـhealthcheck اللي بيسأل هل السيرفر جاهز مش اختبار إن كل الجداول متاحة لكل User. في التطبيق الأوسع، شغّل Query صغيرة بالهوية الفعلية وتأكد إن نسخة الـSchema مناسبة قبل بدء التحميل.

## Trace the connection

الـCompose عندنا فيه db وreport. أول مرة الـdb تبدأ بمجلد Data فاضي هتنفّذ init.sql. بعد كده الـhealthcheck بيتأكد إن السيرفر بيستقبل اتصال، وخدمة التقرير بتشغّل psql على اسم db. النتيجة المفروض 5 و280.

مفيش ports منشورة على جهازك في ملف التدريب. الاتصال بين الخدمتين ماشي على شبكة Compose الداخلية. لو حاولت تفتح نفس الـDatabase من برنامج على Windows من غير إعداد اتصال للمضيف مش هتلاقيها لمجرد إن الـreport بتوصلها.

لو عدّلت init.sql وعملت restart مش شرط أي تعديل يظهر. الـVolume فيها Database اتعملها Initialize قبل كده. استخدم Migration لو عايز تغيّر Table موجود. نفس الفكرة مع تغيير متغير الباسورد بعد أول تشغيل. متحذفش الـVolume عشان تعالج غلطة اتصال قبل ما تفهم عليها إيه.

### Worked example

لو db بتستخدم 5432 داخليًا والمضيف مربوط بـ5433، التطبيق داخل الشبكة يستخدم db:5432. من جهازك تستخدم localhost:5433 لو ربطته محليًا. Volume بيفصل عمر الـData عن الحاوية.

```mermaid
flowchart TD
    A[Report container] -->|db port 5432| B[PostgreSQL]
    C[First run SQL] --> B
    B --> D[Named volume]
```

### PowerShell · من داخل فولدر الجلسة

```powershell
$env:LAB_PASSWORD = [guid]::NewGuid().ToString('N')
docker compose up --abort-on-container-exit --exit-code-from report
docker compose up --abort-on-container-exit --exit-code-from report
docker compose down
```

استخدم نفس جلسة PowerShell ونفس الباسورد طول عمر الـVolume. عشان ترجع في جلسة جديدة هتحتاج نفس القيمة، خزّنها محليًا بأمان لو هتكمل بعدين. قاعدة التدريب معزولة من غير نشر منفذ. أمر down هنا بيسيب الـVolume. لو Database التجربة متهيأة قبل كده، توليد باسورد جديد مش هيغير الباسورد القديم.

### Lab files

[compose.yaml](compose.yaml) · [init.sql](init.sql)

```yaml
name: depi-notes-lab62
services:
  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_PASSWORD: ${LAB_PASSWORD:?Set a temporary LAB_PASSWORD first}
    volumes:
      - labdata:/var/lib/postgresql/data
      - ./init.sql:/docker-entrypoint-initdb.d/01.sql:ro
    healthcheck:
      test: ["CMD-SHELL","pg_isready -U postgres -h 127.0.0.1"]
      interval: 3s
      timeout: 3s
      retries: 20
  report:
    image: postgres:16-alpine
    depends_on:
      db:
        condition: service_healthy
    environment:
      PGPASSWORD: ${LAB_PASSWORD:?Set a temporary LAB_PASSWORD first}
    command: ["psql","-h","db","-U","postgres","-c","SELECT count(*) AS rows, sum(amount) FILTER (WHERE status = 'paid') AS paid FROM orders"]
volumes:
  labdata:
```

### Try it yourself

توقّع عدد الـRows بعد تشغيل لاب Compose مرتين مع نفس الـVolume.

<details>
<summary>Show walkthrough</summary>

5 في المرتين. تهيئة الـData في Database جديدة بتحصل أول مرة فقط، وإعادة تشغيل الـQuery للقراءة مش بتضيف صفوف.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 15](../../Quizzes/15.md) · [Module assignment · 10](../../Assignments/10.md)

[← 61](../../Lectures/61-docker-images-and-containers/README.md) · [All sessions](../../README.md) · [63 →](../../Lectures/63-ci-and-deployment/README.md)
