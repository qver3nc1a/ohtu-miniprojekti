from src import db
from src.database import get_connection

def add_paper(key, author, title, journal, year, volume, number, pages):
    connect = get_connection()
    connect.execute(
        "INSERT INTO papers (key, author, title, journal, year, volume, number, pages) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (key, author, title, journal, year, volume, number, pages)
    )
    connect.commit()
    connect.close()

def get_papers():
    sql = """SELECT id, key, author, title, journal, year, volume, number, pages
             FROM papers"""
    return db.query(sql)

def get_paper_by_id(paper_id):
    sql = """SELECT id, key, author, title, journal, year, volume, number, pages
             FROM papers 
             WHERE id = ?"""
    return db.query(sql, [paper_id])

# def get_paper_by_id(paper_id):
#     sql = """SELECT p.id, p.key, p.author, p.title, p.journal, p.year, p.volume, p.number, p.pages
#              FROM papers p
#              WHERE id = ?"""
#     return db.query(sql, [paper_id])[0]

def delete_paper(paper_id):
    sql = "DELETE FROM papers WHERE id = ?"
    db.execute(sql, [paper_id])