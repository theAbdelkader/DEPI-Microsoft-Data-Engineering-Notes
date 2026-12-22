# 62 · Docker Compose and Networking

Deployment and DevOps　/　[← 61](../../Lectures/61-docker-images-and-containers/README.md) · [All sessions](../../README.md) · [63 →](../../Lectures/63-ci-and-deployment/README.md)

## ليه localhost مش بيوصلني لقاعدة البيانات من جوه Container تانية؟

كل خدمة ليها سياق شبكة مستقل افتراضيًا. Compose بيعرّف Services وNetworks وVolumes. على الشبكة المشتركة استخدم اسم الخدمة ومنفذها الداخلي. نشر منفذ للمضيف مسألة منفصلة.

### مثال

لو db بتستخدم 5432 داخليًا والمضيف مربوط بـ5433، التطبيق داخل الشبكة يستخدم db:5432. من جهازك تستخدم localhost:5433 لو ربطته محليًا. Volume بيفصل عمر البيانات عن الحاوية.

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

استخدم نفس جلسة PowerShell ونفس الباسورد طول عمر الـVolume. عشان ترجع في جلسة جديدة هتحتاج نفس القيمة، خزّنها محليًا بأمان لو هتكمل بعدين. قاعدة التدريب معزولة من غير نشر منفذ. أمر down هنا بيسيب الـVolume. لو قاعدة بيانات التجربة متهيأة قبل كده، توليد باسورد جديد مش هيغير الباسورد القديم.

### ملفات التطبيق

[compose.yaml](compose.yaml) · [init.sql](init.sql)

### جرّب بنفسك

توقّع عدد الصفوف بعد تشغيل لاب Compose مرتين مع نفس الـVolume.

[Quiz 62](../../Quizzes/62.md) · [Assignment 62](../../Assignments/62.md) · [Lab setup](../../START.md)

[← 61](../../Lectures/61-docker-images-and-containers/README.md) · [All sessions](../../README.md) · [63 →](../../Lectures/63-ci-and-deployment/README.md)
