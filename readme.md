# Student Grade Tracker (Python)

This project is a simple command-line based Student Grade Tracker built using core Python concepts. The idea was to work with messy input data, clean it, process it, and then generate some useful outputs like grades, averages, and summaries.

Everything is implemented in a single file:
`part1_grade_tracker.py`

---

## What this project does

The program is divided into 4 parts. Each part focuses on a different concept, but they all connect to the same theme - handling student data.

---

## Task 1 - Cleaning raw student data

The input data is intentionally messy - names have extra spaces and weird casing, roll numbers are strings, and marks are stored as a single string.

A `Student` class is used here to clean things up.

For each student:
- extra spaces are removed
- names are converted to proper format (Title Case)
- roll number is converted to an integer
- marks string is split into a list of integers

There’s also a small validation check to make sure the name only contains alphabets. Based on that, it prints either a ✓ or ✗.

After cleaning, each student is printed in a simple profile card format. At the end, the student with roll number 103 is picked out and their name is printed in both uppercase and lowercase.

This part felt very close to real-world data cleaning.

---

## Task 2 - Marks analysis

This part works with one student and their subjects.

Each subject and mark is processed using a loop, and a grade is assigned based on the mark range.

A small `SubjectRecord` class is used just to keep subject + marks together and calculate grades.

Then:
- total marks are calculated
- average is computed (rounded to 2 decimals)
- highest and lowest scoring subjects are found manually using loops

There’s also a `while` loop where new subjects can be added by the user. The loop runs until "done" is entered.

Input is validated:
- non-numeric values are rejected
- marks outside 0-100 are ignored

After adding new subjects, the updated average is printed.

---

## Task 3 - Class summary

Here, the program works with multiple students.

Each student is represented using a `ClassRecord` class, which calculates:
- average marks
- pass/fail status (pass if average >= 60)

The output is printed as a table with name, average, and status.

While looping through the data, the program also keeps track of:
- how many students passed and failed
- who the topper is
- overall class average

Everything is done using loops instead of shortcuts to keep it simple and clear.

---

## Task 4 - String operations

This part is based on a paragraph (essay).

First, the text is cleaned using `.strip()`. Then a few operations are performed:

- convert to title case  
- count how many times "python" appears  
- replace "python" with "Python 🐍"  
- split the paragraph into sentences  
- print each sentence with numbering  

Also made sure each sentence ends with a period when printed.

---

## How to run

Just run:

> python part1_grade_tracker.py

For Task 2, the program will ask for input - you can add subjects and marks there.