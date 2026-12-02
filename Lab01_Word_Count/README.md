# Lab 1: Setting Up PySpark and Counting Words

This was the first lab of the course. The first part was getting Spark to run on my laptop, and the second part was a small program that counts how many times each word appears in a text file.

## Setup

The lab slides install JDK, Scala, Spark and Hadoop by hand and set the environment variables for each one. I did it more simply: I installed PySpark with pip in a virtual environment in PyCharm, and it comes with its own copy of Spark. Java still has to be installed separately.

My computer name is written in Chinese characters, and Spark can't use it in its internal URLs (`Invalid Spark URL`). That's why the script sets the host to `localhost`. It also tells Spark to use the same Python as PyCharm, which avoids the "Python worker failed to connect back" error on Windows.

## How it works

[article.txt](article.txt) is one long paragraph on a single line.

1. `sc.textFile()` reads the file into an RDD, and `collect()` turns it into a Python list. Since the file is one line, the list has only one string.
2. The text is made lowercase and the punctuation (`, . ? ! ;`) is removed with `re.sub`, so "Life" and "life," count as the same word.
3. `sc.parallelize()` turns the list back into an RDD, and `flatMap` splits it on spaces, so every word becomes its own element.
4. Each word becomes a pair `(word, 1)`, and `reduceByKey` adds up the pairs with the same word.

The slides print the result with `wordCount.foreach(print)`. I used `collect()` and a normal `for` loop instead. `foreach` runs on the executors, so on a real cluster the output wouldn't show up in the console of the driver.

## Result

The article has 144 different words, which is the same as in the lab slides. The most common ones are:

| Word | Count |
|------|-------|
| you | 32 |
| to | 19 |
| the | 10 |
| who | 10 |
| those | 9 |

The full output is in [output.txt](output.txt). The order of the pairs can change between runs, because `reduceByKey` doesn't keep any order.

## Running it

```bash
cd Lab01_Word_Count
python wordcount.py
```

Keep `article.txt` in the same folder as the script.
