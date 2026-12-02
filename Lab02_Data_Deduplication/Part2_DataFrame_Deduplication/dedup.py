import os
import sys

os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable
os.environ['SPARK_LOCAL_HOSTNAME'] = 'localhost'
os.environ['SPARK_LOCAL_IP'] = '127.0.0.1'

import pyspark
os.environ['SPARK_HOME'] = os.path.dirname(pyspark.__file__)

from pyspark.sql import SparkSession
from pyspark.sql import functions

spark = SparkSession.builder \
    .appName("DataDeduplication") \
    .master("local[*]") \
    .config("spark.driver.host", "localhost") \
    .config("spark.driver.bindAddress", "127.0.0.1") \
    .config("spark.ui.showConsoleProgress", "false") \
    .getOrCreate()
spark.sparkContext.setLogLevel("WARN")

df = spark.createDataFrame([
    (1, 144.5, 5.9, 33, 'M'),
    (2, 167.2, 5.4, 45, 'M'),
    (3, 124.1, 5.2, 23, 'F'),
    (4, 144.5, 5.9, 33, 'M'),
    (5, 133.2, 5.7, 54, 'F'),
    (3, 124.1, 5.2, 23, 'F'),
    (5, 129.2, 5.3, 42, 'M'),
], ['id', 'weight', 'height', 'age', 'gender'])

print("Figure 1. Input DataFrame of the raw data")
df.show()
print("Count of rows: {0}".format(df.count()))

print("Count of distinct rows: {0}".format(df.distinct().count()))
df = df.dropDuplicates()
print("After removing completely identical rows:")
df.show()

columns_without_id = [c for c in df.columns if c != 'id']
print("Count of rows ignoring id: {0}".format(
    df.select(columns_without_id).distinct().count()))
df = df.dropDuplicates(subset=columns_without_id)
print("After removing rows identical except for id:")
df.show()

df = df.withColumn('new_id', functions.monotonically_increasing_id())
df = df.select(['new_id'] + columns_without_id)

print("Figure 2. DataFrame after data deduplication")
df.show()

spark.stop()
