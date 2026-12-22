# Optional local demo for an existing PySpark + Java environment.
from pyspark.sql import SparkSession
spark = SparkSession.builder.master('local[1]').appName('paid').getOrCreate()
try:
    df = spark.createDataFrame([(1,120,'paid'),(2,80,'paid'),(1,40,'cancelled'),
                                (3,None,'pending'),(1,80,'paid')], ['customer_id','amount','status'])
    df.filter("status='paid'").groupBy('customer_id').sum('amount').orderBy('customer_id').show()
finally:
    spark.stop()
