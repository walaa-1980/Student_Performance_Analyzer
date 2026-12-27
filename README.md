# Student Performance Analyzer

A simple Python console application for managing student grades and analyzing class performance.

## Features
- Add, view, search and delete student records.
- Calculate student averages and pass/fail status.
- Show class average, highest and lowest performing students, and subject averages.
- Save and load records using a CSV file.
- Validate grades and prevent duplicate student IDs.

## How to run
Install Python 3, extract the folder, open a terminal in the folder and run:

```bash
python main.py
```

No external packages are required. On Windows, `py main.py` also works if the Python launcher is installed.

## Files
- `main.py`: application source code.
- `students.csv`: fictional sample records; the program updates this file when records are added or deleted.
- `sample_output.txt`: output from an actual test run with the sample records.

## Python concepts
Functions, lists, dictionaries, loops, conditions, CSV file handling, and exception handling.

## Rules
Grades must be between 0 and 100. A student passes when their average across the three subjects is at least 50.
