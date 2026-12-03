from src import db
from src.database import get_connection

def add_conference(key, author, title, booktitle, year, month, editor, volume, number, series, pages, organization, note, publisher, address):
    connect = get_connection()
    connect.execute(
        "INSERT INTO conferences (key, author, title, booktitle, year, month, editor, volume, number, series, pages, organization, note, publisher, address) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (key, author, title, booktitle, year, month, editor, volume, number, series, pages, organization, note, publisher, address)
    )
    connect.commit()
    connect.close()

def get_conferences():
    sql = """SELECT id, key, author, title, booktitle, year, month, editor, volume, number, series, pages, organization, note, publisher, address
             FROM conferences"""
    return db.query(sql)

def delete_conference(conference_id):
    sql = "DELETE FROM conferences WHERE id = ?"
    db.execute(sql, [conference_id])

def get_conference_by_id(conference_id):
    sql = """SELECT id, key, author, title, booktitle, year, month, editor, volume, number, series, pages, organization, note, publisher, address
             FROM conferences 
             WHERE id = ?"""
    return db.query(sql, [conference_id])