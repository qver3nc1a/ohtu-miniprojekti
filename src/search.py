from src import db

def search_references(search_term):
    if not search_term:
        return []

    search_term = f"%{search_term}%"

    sql = """
        SELECT id, key, author, title, journal, year, 'paper' AS type
        FROM papers
        WHERE author LIKE ? OR title LIKE ? OR CAST(year AS TEXT) LIKE ?

        UNION ALL

        SELECT id, key, author, title, publisher, year, 'book' AS type
        FROM books
        WHERE author LIKE ? OR title LIKE ? OR CAST(year AS TEXT) LIKE ?

        UNION ALL

        SELECT id, key, author, title, booktitle, year, 'conference' AS type
        FROM conferences
        WHERE author LIKE ? OR title LIKE ? OR CAST(year AS TEXT) LIKE ?
    """

    params = (search_term,) * 9

    return db.query(sql, params)