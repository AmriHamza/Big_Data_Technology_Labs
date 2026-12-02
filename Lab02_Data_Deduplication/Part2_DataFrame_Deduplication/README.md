# Lab 2, Part 2: Removing Duplicates from a DataFrame

In this part the data is a small table of 7 people with the columns `id`, `weight`, `height`, `age` and `gender`. The program creates it directly with `spark.createDataFrame()`. The goal was to clean it so that every person appears once and has a unique id.

The table has three different problems:

* The two rows with id 3 are exactly the same, so one has to go.
* The rows with id 1 and id 4 have the same values and only the id is different. It's the same person recorded twice, so one has to go.
* The two rows with id 5 are different people who got the same id by mistake. Both have to stay, but they need new ids.

Because of the id 5 rows, I couldn't just use `dropDuplicates(["id"])`. That would delete one of the two real people and keep both copies of the person under ids 1 and 4.

## Steps in the code

1. Show the raw table: 7 rows.
2. `dropDuplicates()` with no columns compares everything and removes the identical row: 6 rows.
3. `dropDuplicates(subset=columns_without_id)` compares every column except `id`, which removes the person stored twice: 5 rows.
4. `monotonically_increasing_id()` adds a `new_id` column, and `select()` puts it first and drops the old `id`.

## Result

```
+------+------+------+---+------+
|new_id|weight|height|age|gender|
+------+------+------+---+------+
|     0| 144.5|   5.9| 33|     M|
|     1| 167.2|   5.4| 45|     M|
|     2| 124.1|   5.2| 23|     F|
|     3| 133.2|   5.7| 54|     F|
|     4| 129.2|   5.3| 42|     M|
+------+------+------+---+------+
```

The full console output is in [output.txt](output.txt).

My new ids are 0 to 4, but the lab sheet shows big numbers like `25769803776`. Both are correct. `monotonically_increasing_id()` puts the partition number in the upper bits of the id, so the ids are unique and increasing but not always consecutive. For example, 25769803776 is 3 × 2^33, which means row 0 of partition 3. In my PySpark version, adaptive query execution merges the nearly empty partitions after the shuffle, so all rows end up in partition 0. If I turn it off with `spark.conf.set("spark.sql.adaptive.enabled", "false")`, I get the same big numbers as the lab sheet.

## Running it

```bash
cd Part2_DataFrame_Deduplication
python dedup.py
```

This program doesn't read or write files, so it doesn't need a data folder or the Hadoop files from Part 1. The settings at the top make Spark use the same Python as the IDE and use `localhost` instead of my computer name.
