from src import db
from src.database import get_connection

def add_conference(
    key,
    author,
    title,
    booktitle,
    year,
    month,
    editor,
    volume,
    number,
    series,
    pages,
    organization,
    note,
    publisher,
    address,
):
    connect = get_connection()
    cursor = connect.execute(
        """
        INSERT INTO conferences (
            key, author, title, booktitle, year, month, editor, volume,
            number, series, pages, organization, note, publisher, address
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            key, author, title, booktitle, year, month, editor, volume,
            number, series, pages, organization, note, publisher, address,
        ),
    )
    connect.commit()
    conference_id = cursor.lastrowid
    connect.close()
    return conference_id

def get_conferences():
    sql = """SELECT id, key, author, title, booktitle, year, month, editor,
                    volume, number, series, pages, organization, note, publisher, address
             FROM conferences"""
    return db.query(sql)

def remove_conference(conference_id):
    sql = "DELETE FROM conferences WHERE id = ?"
    db.execute(sql, [conference_id])

def get_conference(conference_id):
    sql = """SELECT id, key, author, title, booktitle, year, month, editor,
                    volume, number, series, pages, organization, note, publisher, address
             FROM conferences
             WHERE id = ?"""
    result = db.query(sql, [conference_id])
    return result[0] if result else None
