import os

from pyspark import SparkConf
from pyspark.ml.classification import LogisticRegression
from pyspark.ml.feature import StringIndexer, VectorIndexer, IndexToString
from pyspark.ml.evaluation import MulticlassClassificationEvaluator
from pyspark.ml.linalg import Vectors
from pyspark.sql import Row
from pyspark.sql import SparkSession

os.environ["SPARK_LOCAL_HOSTNAME"] = "localhost"

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "iris.txt").replace("\\", "/")


def f(x):
    rel = {}
    rel['features'] = Vectors.dense(float(x[0]), float(x[1]), float(x[2]), float(x[3]))
    rel['label'] = str(x[4])
    return rel


spark = (SparkSession.builder.config(conf=SparkConf())
         .master("local[*]")
         .appName("IrisLogisticRegression")
         .config("spark.driver.host", "127.0.0.1")
         .config("spark.driver.bindAddress", "127.0.0.1")
         .config("spark.ui.showConsoleProgress", "false")
         .getOrCreate())
spark.sparkContext.setLogLevel("ERROR")

data = (spark.sparkContext.textFile(DATA_PATH)
        .filter(lambda line: line.strip() != "")
        .map(lambda line: line.split(","))
        .map(lambda p: Row(**f(p)))
        .toDF())
data.show()

labelIndexer = StringIndexer().setInputCol("label").setOutputCol("indexedLabel").fit(data)
data = labelIndexer.transform(data)
featureIndexer = VectorIndexer().setInputCol("features").setOutputCol("indexedFeatures").fit(data)
data = featureIndexer.transform(data)
data.show()

lr = (LogisticRegression()
      .setLabelCol("indexedLabel")
      .setFeaturesCol("indexedFeatures")
      .setMaxIter(100)
      .setRegParam(0.3)
      .setElasticNetParam(0.8))

lrModel = lr.fit(data)
data = lrModel.transform(data)
data.show()

labelConverter = (IndexToString()
                  .setInputCol("prediction")
                  .setOutputCol("predictedLabel")
                  .setLabels(labelIndexer.labels))
data = labelConverter.transform(data)
data.show()
data.select("predictedLabel", "label", "features", "probability").show()

evaluator = (MulticlassClassificationEvaluator()
             .setLabelCol("indexedLabel")
             .setPredictionCol("prediction")
             .setMetricName("accuracy"))
accuracy = evaluator.evaluate(data)
print("Accuracy = %.4f" % accuracy)

spark.stop()
