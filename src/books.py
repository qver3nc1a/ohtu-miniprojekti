from src import db
from src.database import get_connection


def add_book(key, author, title, publisher, year, address):
    connect = get_connection()
    cursor=connect.execute(
        "INSERT INTO books (key, author, title, publisher, year, address) VALUES (?, ?, ?, ?, ?, ?)",
        (key, author, title, publisher, year, address)
    )
    connect.commit()
    book_id = cursor.lastrowid
    connect.close()
    return book_id


def get_books():
    sql = """SELECT id, key, author, title, publisher, year, address
             FROM books"""
    return db.query(sql)

def remove_book(book_id):
    sql = "DELETE FROM books WHERE id = ?"
    db.execute(sql, [book_id])

def get_book(book_id):
    sql = """SELECT id, key, author, title, publisher, year, address
             FROM books
             WHERE id = ?"""
    result = db.query(sql, [book_id])
    return result[0] if result else None
