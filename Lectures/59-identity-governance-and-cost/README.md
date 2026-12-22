# 59 · Identity Governance and Cost

Microsoft Azure · Theory　/　[← 58](../../Lectures/58-azure-processing-choices/README.md) · [All sessions](../../README.md) · [60 →](../../Lectures/60-git-and-collaboration/README.md)

## ليه شخص يقدر يشوف إعدادات حساب التخزين ومش عارف يقرأ الملف؟

Control Plane لإدارة المورد وData Plane للوصول لمحتواه. RBAC بيربط هوية بدور في نطاق. Managed Identity بتسهّل وصول خدمة لهوية مُدارة. Key Vault للأسرار الضرورية وPurview لفهرسة وفهم مصادر البيانات.

### مثال

Pipeline محتاجة تقرأ raw وتكتب curated. افصل الوصول بين المسارين وسجل مالك كل مجموعة ومدة الاحتفاظ. التكلفة بتتأثر بحجم القراءة وحركة البيانات ووقت تشغيل الحسابات.

### جرّب بنفسك

اعمل تقدير لحجم القراءة لـ30 تشغيل كل واحد 100 GB ثم بعد خفضه إلى 8 GB.

[Quiz 59](../../Quizzes/59.md) · [Assignment 59](../../Assignments/59.md) · [Lab setup](../../START.md)

[← 58](../../Lectures/58-azure-processing-choices/README.md) · [All sessions](../../README.md) · [60 →](../../Lectures/60-git-and-collaboration/README.md)
