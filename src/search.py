from src import db

def search_references(search_term):
    if not search_term:
        return []

    search_term = f"%{search_term}%"

    sql = """
        SELECT id, key, author, title, journal, year, 'paper' AS type,
        (SELECT GROUP_CONCAT(tags.name, ', ')
        FROM reference_tags
        JOIN tags ON tags.id = reference_tags.tag_id
        WHERE reference_tags.reference_type = 'paper'
        AND reference_tags.reference_id = papers.id
        ) AS tags
        FROM papers
        WHERE author LIKE ? OR title LIKE ? OR CAST(year AS TEXT) LIKE ?
        OR EXISTS (
            SELECT 1 FROM reference_tags
            JOIN tags ON tags.id = reference_tags.tag_id
            WHERE reference_tags.reference_type = 'paper'
            AND reference_tags.reference_id = papers.id
            AND tags.name LIKE ?
        )

        UNION ALL

        SELECT id, key, author, title, publisher, year, 'book' AS type,
        (SELECT GROUP_CONCAT(tags.name, ', ')
        FROM reference_tags
        JOIN tags ON tags.id = reference_tags.tag_id
        WHERE reference_tags.reference_type = 'book'
        AND reference_tags.reference_id = books.id
        ) AS tags
        FROM books
        WHERE author LIKE ? OR title LIKE ? OR CAST(year AS TEXT) LIKE ?
        OR EXISTS (
            SELECT 1 FROM reference_tags
            JOIN tags ON tags.id = reference_tags.tag_id
            WHERE reference_tags.reference_type = 'book'
            AND reference_tags.reference_id = books.id
            AND tags.name LIKE ?
        )

        UNION ALL

        SELECT id, key, author, title, booktitle, year, 'conference' AS type,
        (SELECT GROUP_CONCAT(tags.name, ', ')
        FROM reference_tags
        JOIN tags ON tags.id = reference_tags.tag_id
        WHERE reference_tags.reference_type = 'conference'
        AND reference_tags.reference_id = conferences.id
        ) AS tags
        FROM conferences
        WHERE author LIKE ? OR title LIKE ? OR CAST(year AS TEXT) LIKE ?
        OR EXISTS (
            SELECT 1 FROM reference_tags
            JOIN tags ON tags.id = reference_tags.tag_id
            WHERE reference_tags.reference_type = 'conference'
            AND reference_tags.reference_id = conferences.id
            AND tags.name LIKE ?
        )
    """

    params = (search_term,) * 12

    return db.query(sql, params)