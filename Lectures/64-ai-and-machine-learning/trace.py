actual={2,4,6,8,12}
alerts=set(range(1,11))
tp=len(actual & alerts)
print('precision',tp/len(alerts))
print('recall',tp/len(actual))
print('missed',sorted(actual-alerts))
