## Local Git lab · PowerShell

افتح فولدر تجريبي جديد فاضي خارج الريبو. محتاج Git بهوية محلية معدة عندك. التجربة مش بترفع حاجة.

```powershell
git init
'paid = 280' | Set-Content metric.txt
git add metric.txt
git diff --staged
git commit -m "Document the paid revenue baseline"
git switch -c exercise/refund
'refund = 20' | Add-Content metric.txt
git diff
git status --short
```

آخر تعديل لسه في Working Tree. جرّب `git add metric.txt` وشوف الفرق بين `git diff` و`git diff --staged`. فكّر قبل الدمج هل 260 ده Net Revenue ولا تعريف جديد لنفس العمود.
