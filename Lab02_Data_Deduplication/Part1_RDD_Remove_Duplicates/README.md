# Lab 2, Part 1: Merging Two Files and Removing Duplicates (RDD)

The task was to write a standalone Spark application that merges two files, A and B, removes the repeated lines and saves the result as a new file C. Only the RDD API was allowed.

Each line in the files is a date and a letter, for example `20170101 x`. A.txt has 6 lines and B.txt has 5. Two lines (`20170102 y` and `20170103 x`) are in both files.

## How it works

1. `sc.textFile("./data/*.txt")` reads both files at once, so A and B end up in the same RDD.
2. Empty lines are filtered out.
3. Each line is split on the space into a `(date, letter)` tuple.
4. `distinct()` removes the repeated tuples.
5. `sortBy` sorts by date and then by letter, so the order matches the example in the lab sheet.
6. The tuples are joined back into lines and saved with `coalesce(1).saveAsTextFile()`. Spark always calls the output file `part-00000`, so at the end I copy it to `C.txt`.

The lab sheet gave a starting snippet that used `groupByKey()` and then kept `x[1][0]`. I didn't use it, because it keeps only one letter for each date. For example, `20170101` has both `x` and `y`, so one of them would be lost, and the result would have 6 lines instead of 9. On a recent PySpark version that snippet doesn't even run, because the grouped values can't be indexed with `[0]`.

## Result

11 lines go in, 2 duplicates are removed, and 9 lines come out. [C.txt](C.txt) is exactly the same as the expected file C in the lab sheet:

```
20170101 x
20170101 y
20170102 y
20170103 x
20170104 y
20170104 z
20170105 y
20170105 z
20170106 z
```

## Running it

```bash
cd Part1_RDD_Remove_Duplicates
python remove_duplicates.py
```

If the old `result/` folder exists, the script deletes it first, because Spark won't write into a folder that already exists.

On Windows I had two problems, and the fixes are in the code:

* My computer name is in Chinese characters, and Spark can't use it in its internal URLs (`Invalid Spark URL`). Setting the host to `localhost` fixed it.
* Saving files on Windows needs `winutils.exe` and `hadoop.dll`. The script points `HADOOP_HOME` to a `hadoop/` folder next to it. I didn't upload those two files here, so if you run it on Windows, put them in `hadoop/bin/` (I got the Hadoop 3.4 versions from the kontext-tech/winutils repo). Linux and macOS don't need them.
