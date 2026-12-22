total = 0
for key,status,amount in [(101,'paid','120'),(102,'paid','80'),
    (103,'cancelled','40'),(104,'pending',''),(105,'paid','80')]:
    before = total
    if status == 'paid':
        total += int(amount)
    print(key, status, before, total)
