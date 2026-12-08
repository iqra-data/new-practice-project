import sqlite3

def summarize(rows):
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE TABLE sales(region TEXT, cents INTEGER CHECK(cents >= 0))")
        db.executemany("INSERT INTO sales VALUES (?, ?)", rows)
        return db.execute("SELECT region, SUM(cents), COUNT(*) FROM sales GROUP BY region ORDER BY region").fetchall()

if __name__ == "__main__":
    print(summarize([("North",1250),("North",750),("South",500)]))
