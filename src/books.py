from src import db
from src.database import get_connection


def add_book(key, author, title, publisher, year, address):
    connect = get_connection()
    connect.execute(
        "INSERT INTO books (key, author, title, publisher, year, address) VALUES (?, ?, ?, ?, ?, ?)",
        (key, author, title, publisher, year, address)
    )
    connect.commit()
    connect.close()


def get_books():
    sql = """SELECT id, key, author, title, publisher, year, address
             FROM books"""
    return db.query(sql)

def get_book_by_id(book_id):
    sql = """SELECT id, key, author, title, publisher, year, address
             FROM books 
             WHERE id = ?"""
    return db.query(sql, [book_id])

def delete_book(book_id):
    sql = "DELETE FROM books WHERE id = ?"
    db.execute(sql, [book_id])