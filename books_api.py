
import requests
import sqlite3

# Step 1: Fetch books from Open Library API
url = "https://openlibrary.org/search.json?q=python"

response = requests.get(url)
data = response.json()

books = data.get("docs", [])

# Step 2: Connect to SQLite database
connection = sqlite3.connect("books.db")
cursor = connection.cursor()

# Step 3: Create books table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        publication_year INTEGER
    )
""")

# Step 4: Clear old records
cursor.execute("DELETE FROM books")

# Step 5: Insert API data into SQLite
for book in books[:10]:
    title = book.get("title", "Unknown")
    authors = book.get("author_name") or ["Unknown"]
    year = book.get("first_publish_year")

    author = ", ".join(authors)

    cursor.execute("""
        INSERT INTO books (title, author, publication_year)
        VALUES (?, ?, ?)
    """, (title, author, year))

# Step 6: Save changes
connection.commit()
print("10 books saved successfully in SQLite!")

connection.close()

# Step 7: Retrieve and display saved books
connection = sqlite3.connect("books.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM books")
saved_books = cursor.fetchall()

print("\nBooks retrieved from SQLite database:")
for book in saved_books:
    print(book)

connection.close()

