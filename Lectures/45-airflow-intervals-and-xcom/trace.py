from datetime import date,timedelta
start=date(2026,1,1)
for i in (0,1,0):
    day=start+timedelta(days=i)
    print('orders/day='+day.isoformat(),day,day+timedelta(days=1))
