import argparse
import csv
import sqlite3
from pathlib import Path

DB_PATH = Path("bookmarks.db")

def connect(path=DB_PATH):
    db = sqlite3.connect(path)
    db.execute("create table if not exists bookmarks (url text primary key, title text, tags text, summary text)")
    return db

def add_bookmark(db, url, title, tags="", summary=""):
    db.execute(
        "insert or replace into bookmarks(url, title, tags, summary) values (?, ?, ?, ?)",
        (url, title, tags, summary),
    )
    db.commit()

def import_csv(db, path):
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            add_bookmark(db, row["url"], row.get("title", ""), row.get("tags", ""), row.get("summary", ""))

def search(db, query):
    like = f"%{query.lower()}%"
    rows = db.execute(
        "select url, title, tags, summary from bookmarks where lower(url || title || tags || summary) like ? order by title",
        (like,),
    )
    return rows.fetchall()

def main(argv=None):
    parser = argparse.ArgumentParser(description="Tiny bookmark knowledge base.")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    add.add_argument("url")
    add.add_argument("title")
    add.add_argument("--tags", default="")
    add.add_argument("--summary", default="")
    imp = sub.add_parser("import")
    imp.add_argument("csv_file")
    find = sub.add_parser("search")
    find.add_argument("query")
    args = parser.parse_args(argv)
    db = connect()
    if args.command == "add":
        add_bookmark(db, args.url, args.title, args.tags, args.summary)
    elif args.command == "import":
        import_csv(db, args.csv_file)
    elif args.command == "search":
        for url, title, tags, summary in search(db, args.query):
            print(f"{title} <{url}> [{tags}] {summary}")

if __name__ == "__main__":
    main()
