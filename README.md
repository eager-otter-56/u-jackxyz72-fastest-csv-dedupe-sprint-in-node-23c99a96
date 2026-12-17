[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/eager-otter-56/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/eager-otter-56/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

# Fastest CSV Dedupe Sprint in Node

Judged-text entry: `main.py` (stdlib only) writes `/output/entry.txt`
containing a short Node program `main.mjs` (≤1000 characters).

## The Node program

- Finds the single `/input/<id>.in` file and writes `/output/<id>.out`.
- Reads the file once, splits on `\n`, and compares rows as whole lines —
  no CSV field parsing, since the spec is exact whole-line duplicates.
  A trailing `\r` stays part of the line, so CRLF input round-trips as CRLF.
- The phantom line after a final newline is dropped, and one further
  trailing empty line (LF or CRLF) is ignored.
- Header is emitted once, unchanged, and is not put in the seen-set, so a
  data row identical to the header is kept (it is not a duplicate data row).
- One pass with a `Set` for O(1) exact-line lookups, first occurrence and
  original order kept, one `join` + one write; every output line ends
  with a newline. Empty input produces empty output.

## Test

`python3 test_dedupe.py` extracts the entry via `main.py`, points a copy of
the program at temp input/output dirs (path literals only), and checks
byte-exact outputs for duplicates, header-only, trailing empty line,
missing final newline, CRLF, empty input, and header-equal data rows.
