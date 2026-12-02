# Big Data Technology Labs

This repository has my lab work for the Introduction to Big Data Technology course at Nanjing University of Information Science and Technology (NUIST), where I study Computer Science and Technology.

All the labs are written in Python with PySpark and run on my own laptop in Spark local mode.

## Labs

| Lab | Topic | Folder |
|-----|-------|--------|
| 1 | Setting up PySpark and counting word frequencies in a text file | [Lab01_Word_Count](Lab01_Word_Count/) |
| 2 | Removing duplicate data with RDDs and DataFrames | [Lab02_Data_Deduplication](Lab02_Data_Deduplication/) |
| 3 | Iris classification with logistic regression (MLlib) | [Lab03_Logistic_Regression](Lab03_Logistic_Regression/) |

Every lab folder has its own README that explains the task, how I solved it and the result.

## Setup

You need Python 3, Java 8 or newer (Spark needs it), PySpark and NumPy (Lab 3 uses it):

```bash
pip install -r requirements.txt
```

I worked in PyCharm on Windows. The scripts use relative paths, so run each one from inside its own folder.
