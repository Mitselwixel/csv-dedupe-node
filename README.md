# Fastest CSV Dedupe Sprint in Node

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Mitselwixel/csv-dedupe-node/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Mitselwixel/csv-dedupe-node/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A short, dependency-free Node program that deduplicates a CSV file by whole
lines: the header is printed once and unchanged, then the first occurrence of
each data line is kept in its original order. One trailing blank line is
ignored, and every output line ends with a newline. The implementation reads
the file once, makes a single pass with a `Set`, and writes the result once.

## Run

Generate the entry text (the Node program, `main.mjs`):

```sh
python3 main.py        # writes /output/entry.txt
```

Save that text as `main.mjs`, then run it either with explicit paths:

```sh
node main.mjs /input/data.in /output/data.out
```

or with no arguments, in which case it finds the `.in` file in `/input` and
writes the matching `.out` file to `/output`:

```sh
node main.mjs
```
