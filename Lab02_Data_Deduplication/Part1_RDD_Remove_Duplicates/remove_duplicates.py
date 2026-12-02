import os
import shutil

from pyspark import SparkConf, SparkContext

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HADOOP_HOME = os.path.join(BASE_DIR, "hadoop")
os.environ["HADOOP_HOME"] = HADOOP_HOME
os.environ["PATH"] = os.path.join(HADOOP_HOME, "bin") + os.pathsep + os.environ["PATH"]
os.environ["SPARK_LOCAL_HOSTNAME"] = "localhost"

OUTPUT_DIR = "./result"

if os.path.exists(OUTPUT_DIR):
    shutil.rmtree(OUTPUT_DIR)

conf = (
    SparkConf()
    .setMaster("local")
    .setAppName("RemoveDuplicates")
    .set("spark.driver.host", "localhost")
    .set("spark.driver.bindAddress", "127.0.0.1")
)
sc = SparkContext(conf=conf)

lines = sc.textFile("./data/*.txt")
lines = lines.filter(lambda x: x.strip() != "")
lines = lines.map(lambda x: x.split(" ")).map(
    lambda x: (str(x[0]).strip(), str(x[1]).strip())
)
RDD = lines.distinct().sortBy(lambda x: (x[0], x[1]))
output = RDD.map(lambda x: x[0] + " " + x[1])

for line in output.collect():
    print(line)

output.coalesce(1).saveAsTextFile(OUTPUT_DIR)

shutil.copy(os.path.join(OUTPUT_DIR, "part-00000"), "./C.txt")

sc.stop()
