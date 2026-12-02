import os
import re
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable
os.environ["SPARK_LOCAL_HOSTNAME"] = "localhost"

from pyspark import SparkConf, SparkContext

conf = (SparkConf().setAppName("Word Count").setMaster("local[*]")
        .set("spark.driver.host", "localhost")
        .set("spark.driver.bindAddress", "127.0.0.1"))
sc = SparkContext(conf=conf)
sc.setLogLevel("OFF")

script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "article.txt")
text = sc.textFile(file_path)
textList = text.collect()
print(textList)

textList[0] = textList[0].lower()
punctuation = ",.?!;"
textList[0] = re.sub(r"[%s]*" % punctuation, "", textList[0])

textRDD = sc.parallelize(textList)
words = textRDD.flatMap(lambda x: x.split(" "))
wordPairs = words.map(lambda x: (x, 1))
wordCount = wordPairs.reduceByKey(lambda x, y: x + y)

for pair in wordCount.collect():
    print(pair)
print("Total distinct words: " + str(wordCount.count()))

sc.stop()
