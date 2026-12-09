from src import db
from src.database import get_connection

def add_paper(key, author, title, journal, year, volume, number, pages):
    connect = get_connection()
    cursor=connect.execute(
        "INSERT INTO papers (key, author, title, journal, year, volume, number, pages) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (key, author, title, journal, year, volume, number, pages)
    )
    connect.commit()
    paper_id = cursor.lastrowid
    connect.close()
    return paper_id

def get_papers():
    sql = """SELECT id, key, author, title, journal, year, volume, number, pages
             FROM papers"""
    return db.query(sql)

def remove_paper(paper_id):
    sql = "DELETE FROM papers WHERE id = ?"
    db.execute(sql, [paper_id])

def get_paper(paper_id):
    sql = """SELECT id, key, author, title, journal, year, volume, number, pages
             FROM papers
             WHERE id = ?"""
    result = db.query(sql, [paper_id])
    return result[0] if result else None
