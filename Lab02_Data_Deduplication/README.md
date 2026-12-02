# Lab 2: Data Deduplication with Spark

This lab had two parts. Both are about removing duplicate data, but the first part uses RDDs and the second uses DataFrames.

* [Part 1](Part1_RDD_Remove_Duplicates/): merge two text files and remove the duplicate lines (RDD API).
* [Part 2](Part2_DataFrame_Deduplication/): clean a small table of people and give everyone a unique id (DataFrame API).

What I took away from this lab is that the hard part is deciding what counts as a duplicate. In Part 1 a duplicate is a whole line, so `distinct()` is enough. In Part 2 the same table has three different problems, and each one needs its own fix. Doing the same task with both APIs also showed me how much easier DataFrames are when the data has named columns.
