# 59 · Identity Governance and Cost

Microsoft Azure · Theory　/　[← 58](../../Lectures/58-azure-processing-choices/README.md) · [All sessions](../../README.md) · [60 →](../../Lectures/60-git-and-collaboration/README.md)

## ليه شخص يقدر يشوف إعدادات حساب التخزين ومش عارف يقرأ الملف؟

Control Plane لإدارة المورد وData Plane للوصول لمحتواه. RBAC بيربط هوية بدور في نطاق. Managed Identity بتسهّل وصول خدمة لهوية مُدارة. Key Vault للأسرار الضرورية وPurview لIndexة وفهم مصادر الـData.

## Review an access request

فريق الـAnalytics عايز يشوف إجمالي كل مدينة. قبل ما أديه وصول للـLake كلها، أحدد المسار اللي فيه النتيجة النهائية. خدمة التحويل محتاجة قراءة raw وكتابة curated، والمحلل محتاج قراءة curated بس. بكتب الـArray دي قبل اختيار الدور.

الـManaged Identity بتحدد مين الخدمة، والدور مع الـScope بيحدد ينفع تعمل إيه على أنهي مورد. وجود هوية مش معناه إن ليها الصلاحيات تلقائي. لو المصدر الخارجي محتاج سر، خزنه في مكان مخصص وحدد مين يقدر يسترجعه. بلاش تحطه في Notebook أو Log.

في متابعة التكلفة سجّل الـQuery والفترة وحجم الـBytes المتقريّة. قارن عدد مرات التحديث باستخدام التقرير الحقيقي. تقرير بيتفتح كل يوم الساعة 9 ممكن ميحتاجش إعادة حساب آخر سنتين كل خمس دقايق. اتفق على Freshness الأول.

### Worked example

Pipeline محتاجة تقرأ raw وتكتب curated. افصل الوصول بين المسارين وسجل مالك كل مجموعة ومدة الاحتفاظ. التكلفة بتتأثر بحجم القراءة وحركة الـData ووقت تشغيل الحسابات.

### Try it yourself

اعمل تقدير لحجم القراءة لـ30 تشغيل كل واحد 100 GB ثم بعد خفضه إلى 8 GB.

<details>
<summary>Show walkthrough</summary>

3000 مقابل 240 GB، انخفاض 92% في الحجم. الفاتورة الكاملة ممكن تختلف بسبب عناصر تكلفة تانية.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 14](../../Quizzes/14.md) · [Module assignment · 09](../../Assignments/09.md)

[← 58](../../Lectures/58-azure-processing-choices/README.md) · [All sessions](../../README.md) · [60 →](../../Lectures/60-git-and-collaboration/README.md)
