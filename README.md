# EdBytes Milestone 3: A Word Report from a Text File

This project reads the supplied UTF-8 sample notes and prints their line count, word count, and five most common cleaned words. It uses only Python's standard library.

## Features

- Reads a complete text file with `pathlib` and a `with` block using UTF-8.
- Counts lines, including blank lines, and whitespace-separated pieces.
- Lowercases words and strips the supplied punctuation from their ends before counting frequencies.
- Shows a friendly error when the requested file does not exist.
- Handles an empty file without failing.

## Requirements

Python 3.10 or newer. No third-party packages are needed.

## Run the report

From this project folder:

```text
python word_report.py
```

On Windows, the Python launcher also works:

```text
py -3 word_report.py
```

To report on another text file, pass its path:

```text
python word_report.py path/to/file.txt
```

## Test a missing file

```text
python word_report.py no-such-file.txt
```

The program prints a friendly `Error: file not found` message and exits without a traceback. The captured run is in [outputs/missing-file-test.txt](outputs/missing-file-test.txt).

## Functions

- `read_text(path)` opens and returns the complete UTF-8 file contents. It reports a missing file and returns `None` in that case.
- `clean_words(text)` splits on whitespace, lowercases each piece, strips `PUNCTUATION` from both ends, and skips empty results.
- `top_words(words, how_many=5)` uses `collections.Counter` to return the most common `(word, count)` pairs.
- `main()` selects the default `notes.txt` or a path from the command line and prints the report.

The word count follows the task's definition of pieces separated by spaces or line breaks. Punctuation is stripped for the frequency report; it does not change the total piece count.

## What I learned

I learned how to read a whole text file safely with `pathlib`, clean words consistently before counting them, and handle a missing path without exposing a traceback.

## Project structure

```text
EdBytes-Milestone-3/
├── word_report.py
├── notes.txt
├── README.md
├── PASS-CHECKLIST.md
└── outputs/
    ├── notes-report.txt
    └── missing-file-test.txt
```

## Example output

The sample file produces this actual report:

```text
Word report for notes.txt
Line count: 11
Word count: 108
Five most common cleaned words:
  the: 8
  and: 6
  reading: 5
  books: 4
  library: 3
```

The captured terminal output is also saved in [outputs/notes-report.txt](outputs/notes-report.txt).
