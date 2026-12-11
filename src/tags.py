from src.database import get_connection


def add_tag(name):
    connect = get_connection()
    connect.execute(
        "INSERT OR IGNORE INTO tags (name) VALUES (?)",
        (name,)
    )
    connect.commit()

    result = connect.execute(
        "SELECT id FROM tags WHERE name = ?",
        (name,)
    ).fetchone()

    connect.close()
    return result[0]


def add_tag_to_reference(reference_type, reference_id, tag_name):
    tag_id = add_tag(tag_name)

    connect = get_connection()
    connect.execute(
        """INSERT OR IGNORE INTO reference_tags
           (reference_type, reference_id, tag_id)
           VALUES (?, ?, ?)""",
        (reference_type, reference_id, tag_id)
    )
    connect.commit()
    connect.close()


def get_reference_tags(reference_type, reference_id):
    connect = get_connection()
    result = connect.execute(
        """SELECT tags.id, tags.name
           FROM tags
           JOIN reference_tags ON tags.id = reference_tags.tag_id
           WHERE reference_tags.reference_type = ?
           AND reference_tags.reference_id = ?""",
        (reference_type, reference_id)
    ).fetchall()

    connect.close()
    return result
