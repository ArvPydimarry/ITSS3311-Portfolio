# A4 — Student Grade Book Lookup




## What it does




Looks up a name in a dictionary of score lists and reports the average, maximum, count above average, and descending sorted scores. For an unknown name, it offers to add comma-separated integer scores and reports the same statistics.




## How to run




From this project folder, with Python 3 installed:




```sh
python3 grade_book_lookup.py
```




Try Student A, or an unknown name and Y followed by 80,90,100. Entries are in memory only; malformed scores are not handled. All bundled records are synthetic replacements, not actual student grades.




## Example run


![Grade Book Lookup terminal screenshot](run.png)




## Career Map discussion




**Why does it matter whether a function changes the original data or works on a copy?**

Changing the original data can affect other parts of a program that depend on it. In my grade book, I used sorted() to display scores from highest to lowest without changing the original list. A business reporting system can use the same approach to show ranked results while preserving the order of its source records. This helps prevent accidental changes and keeps the underlying data reliable.



