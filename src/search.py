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

def filter_references(
    reference_types, title, author, year, tags, sort_field="title", sort_direction="ASC"
):

    params_per_type = (
        author, author, f"%{author}%",
        title, title, f"%{title}%",
        year, year, f"%{year}%",
        tags, tags, f"%{tags}%",
    )
    queries = []
    
    if "paper" in reference_types:
        queries.append("""
            SELECT id, key, author, title, journal, year, 'paper' AS type,
            (SELECT GROUP_CONCAT(tags.name, ', ')
            FROM reference_tags
            JOIN tags ON tags.id = reference_tags.tag_id
            WHERE reference_tags.reference_type = 'paper'
            AND reference_tags.reference_id = papers.id
            ) AS tags
            FROM papers
            WHERE (? IS NULL OR ? = '' OR author LIKE ?)
            AND (? IS NULL OR ? = '' OR title LIKE ?)
            AND (? IS NULL OR ? = '' OR CAST(year AS TEXT) LIKE ?)
            AND (? IS NULL OR ? = '' OR EXISTS (
                SELECT 1 FROM reference_tags
                JOIN tags ON tags.id = reference_tags.tag_id
                WHERE reference_tags.reference_type = 'paper'
                AND reference_tags.reference_id = papers.id
                AND tags.name LIKE ?
            ))
        """)
    if "book" in reference_types:
        queries.append("""
            SELECT id, key, author, title, publisher, year, 'book' AS type,
            (SELECT GROUP_CONCAT(tags.name, ', ')
            FROM reference_tags
            JOIN tags ON tags.id = reference_tags.tag_id
            WHERE reference_tags.reference_type = 'book'
            AND reference_tags.reference_id = books.id
            ) AS tags
            FROM books
            WHERE (? IS NULL OR ? = '' OR author LIKE ?)
            AND (? IS NULL OR ? = '' OR title LIKE ?)
            AND (? IS NULL OR ? = '' OR CAST(year AS TEXT) LIKE ?)
            AND (? IS NULL OR ? = '' OR EXISTS (
                SELECT 1 FROM reference_tags
                JOIN tags ON tags.id = reference_tags.tag_id
                WHERE reference_tags.reference_type = 'book'
                AND reference_tags.reference_id = books.id
                AND tags.name LIKE ?
            ))
        """)
    if "conference" in reference_types:
        queries.append("""
            SELECT id, key, author, title, booktitle, year, 'conference' AS type,
            (SELECT GROUP_CONCAT(tags.name, ', ')
            FROM reference_tags
            JOIN tags ON tags.id = reference_tags.tag_id
            WHERE reference_tags.reference_type = 'conference'
            AND reference_tags.reference_id = conferences.id
            ) AS tags
            FROM conferences
            WHERE (? IS NULL OR ? = '' OR author LIKE ?)
            AND (? IS NULL OR ? = '' OR title LIKE ?)
            AND (? IS NULL OR ? = '' OR CAST(year AS TEXT) LIKE ?)
            AND (? IS NULL OR ? = '' OR EXISTS (
                SELECT 1 FROM reference_tags
                JOIN tags ON tags.id = reference_tags.tag_id
                WHERE reference_tags.reference_type = 'conference'
                AND reference_tags.reference_id = conferences.id
                AND tags.name LIKE ?
            ))
        """)

    if not queries:
        return []

    sort_columns = {
        "title": "title COLLATE NOCASE",
        "author": "author COLLATE NOCASE",
        "year": "CAST(year AS INTEGER)",
    }
    sort_column = sort_columns.get(sort_field, sort_columns["title"])
    direction = sort_direction if sort_direction in {"ASC", "DESC"} else "ASC"

    sql = (
        f"SELECT * FROM ({' UNION ALL '.join(queries)}) AS filtered_references "
        f"ORDER BY {sort_column} {direction}"
    )
    params = params_per_type * len(queries)
    return db.query(sql, params)