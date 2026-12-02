# Lab 3: Iris Classification with Logistic Regression (MLlib)

In this lab I used MLlib, Spark's machine learning library, to train a logistic regression model on the iris dataset. [iris.txt](iris.txt) has 150 flowers, 50 of each species (setosa, versicolor and virginica). Each line has four measurements and the species name:

```
5.1,3.5,1.4,0.2,Iris-setosa
```

The lab sheet asked for three things: load the data into a DataFrame with the columns `[features, label]`, train a logistic regression model that predicts the species, and evaluate its accuracy.

## How it works

1. Each line is split at the commas. The four numbers become a vector with `Vectors.dense` (the `features` column), and the species name becomes `label`.
2. `StringIndexer` turns the species names into numbers in `indexedLabel`: setosa 0.0, versicolor 1.0 and virginica 2.0.
3. `VectorIndexer` creates `indexedFeatures`. All four measurements have more than 20 different values, so they stay as normal numbers.
4. `LogisticRegression` is trained with the parameters from the lab sheet: `maxIter=100`, `regParam=0.3` and `elasticNetParam=0.8`. It adds `rawPrediction`, `probability` and `prediction`.
5. `IndexToString` turns the predicted numbers back into species names in `predictedLabel`.
6. `MulticlassClassificationEvaluator` compares the predictions with the real labels.

I had to change a few things in the reference code from the lab sheet:

* It was written for Python 2 (`print accuracy`), so I used `print()`.
* The evaluator didn't set a metric, and by default it returns the F1 score, not the accuracy. I added `setMetricName("accuracy")` because the task asks for the accuracy.
* I build the path to iris.txt from the script's own folder, so it works no matter which working directory PyCharm uses.
* I added the localhost settings because of my computer name, and I turned off the progress bar because it was breaking the tables in the PyCharm console.

## Result

```
Accuracy = 0.8200
```

That's 123 out of 150 flowers classified correctly. Setosa and virginica are always right. All 27 mistakes are versicolor flowers, which sit between the other two species in their measurements. The strong L1 regularisation from the lab sheet also sets the weights of both sepal measurements to zero, so the model only uses the petal measurements. That's why the accuracy isn't higher.

The model is tested on the same data it was trained on, because that's what the lab sheet asks for. So 0.82 shows how well it fits this data, not how well it would do on new flowers. For that you would split the data first, for example with `randomSplit`.

The full console output is in [output.txt](output.txt).

## Running it

```bash
cd Lab03_Logistic_Regression
python lab3_logistic_regression.py
```

Keep `iris.txt` in the same folder as the script.
