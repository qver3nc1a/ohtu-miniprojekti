import sqlite3


def get_connection():
    connection = sqlite3.connect("database.db")
    return connection


def create_tables():
    connect = get_connection()

    connect.execute("""
            CREATE TABLE IF NOT EXISTS all_references (
                id INTEGER PRIMARY KEY,
                ref_type TEXT NOT NULL,
                key TEXT NOT NULL,
                author TEXT,
                editor TEXT,
                title TEXT,
                booktitle TEXT,
                publisher TEXT,
                school TEXT,
                institution TEXT,
                journal TEXT,
                year INTEGER,
                volume TEXT,
                number TEXT,
                chapter TEXT,
                pages TEXT,
                series TEXT,
                type TEXT,
                howpublished TEXT,
                address TEXT,
                edition TEXT,
                month TEXT,
                organization TEXT,
                note TEXT
            );
        """)

    # Luo paperit
    connect.execute("""
        CREATE TABLE IF NOT EXISTS papers (
            id INTEGER PRIMARY KEY,
            key TEXT NOT NULL,
            author TEXT NOT NULL,
            title TEXT NOT NULL,
            journal TEXT,
            year INTEGER,
            volume TEXT,
            number TEXT,
            pages TEXT
        );
    """)

    # Luo kirjat
    connect.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY,
            key TEXT NOT NULL,
            author TEXT NOT NULL,
            title TEXT NOT NULL,
            publisher TEXT,
            year INTEGER,
            address TEXT
        );
    """)

    # Luo konferenssit
    connect.execute("""
        CREATE TABLE IF NOT EXISTS conferences (
            id INTEGER PRIMARY KEY,
            key TEXT NOT NULL,
            author TEXT NOT NULL,
            title TEXT NOT NULL,
            booktitle TEXT,
            year INTEGER,
            month TEXT,
            editor TEXT,
            volume TEXT,
            number TEXT,
            series TEXT,
            pages TEXT,
            organization TEXT,
            note TEXT,
            publisher TEXT,
            address TEXT
        );
    """)


    # Luo tägit
    connect.execute("""
        CREATE TABLE IF NOT EXISTS tags (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE
        );
    """)


    # Yhdistää tägit viitteisiin
    connect.execute("""
        CREATE TABLE IF NOT EXISTS reference_tags (
            id INTEGER PRIMARY KEY,
            reference_type TEXT NOT NULL,
            reference_id INTEGER NOT NULL,
            tag_id INTEGER NOT NULL,
            FOREIGN KEY (tag_id) REFERENCES tags(id),
            UNIQUE (reference_type, reference_id, tag_id)
        );
    """)


    connect.commit()
    connect.close()

def reset_database():
    connection = get_connection()
    try:
        for table in ("conferences", "books", "papers", "all_references"):
            connection.execute(f"DROP TABLE IF EXISTS {table}")
        connection.commit()
    finally:
        connection.close()

    create_tables()
