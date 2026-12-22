events=[(8,8,50),(9,11,20),(12,12,80)]
decision=10
print(sum(v for happened,available,v in events if happened<decision))
print(sum(v for happened,available,v in events if happened<decision and available<decision))
