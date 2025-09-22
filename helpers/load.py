import sqlite3


def load(lst: list) -> None:
    conn = sqlite3.connect("data/books.db")
    cur = conn.cursor()
    cur.execute("""
            CREATE TABLE IF NOT EXISTS books (
                title TEXT,
                price FLOAT,
                availability TEXT
                )
        """)

    q = """INSERT INTO books (title, price, availability) VALUES (:title, :price, :availability)"""
    cur.executemany(q, lst)
    conn.commit()
    # to verify the insertion
    cur.execute("SELECT * FROM books")
    rows = cur.fetchall()
    for row in rows:
        print(row)
    conn.close()
