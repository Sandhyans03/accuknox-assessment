AccuKnox Assessment – Python Programs

This repository contains three Python programs created as part of the AccuKnox assessment. These programs cover API data fetching, student score analysis, CSV file handling and database operations.

1. Purpose of Each Script

books_api.py

This program collects book details such as title, author and publication year from an online API. It stores the information in an SQLite database and displays the saved book details.

student_scores.py

This program collects student marks from an online API. It calculates the average marks for different subjects and displays the results in a bar chart.

csv_to_database.py

This program reads names and email addresses from a CSV file and stores the information in an SQLite database.

2. How to Run

First, install Python on your system.

Open the terminal in the project folder and install the required external libraries:

```bash
pip install requests matplotlib
```

Run each Python program separately:

```bash
python books_api.py
python student_scores.py
python csv_to_database.py
```

Make sure the `users.csv` file is in the same folder as `csv_to_database.py`.

3. Libraries Needed

- requests:Used to get data from online APIs.
- sqlite3:Used to create and work with SQLite databases.
- csv:Used to read data from CSV files.
- matplotlib:Used to create the bar chart.

Note: The `sqlite3` and `csv` libraries are already included with Python, so they do not need to be installed separately.

4. Assumptions

- An active internet connection is required to access the APIs.
- The APIs should return data in the expected JSON format.
- The CSV file should contain the required name and email columns.
- Python should be installed on the system.
- The database files are stored locally in the project folder.
