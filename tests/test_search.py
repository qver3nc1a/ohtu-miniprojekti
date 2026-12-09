import sqlite3
from unittest.mock import patch

from src import app as app_module
from src.search import filter_references


def test_filter_references_returns_only_selected_types():
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    connection.executescript("""
        CREATE TABLE papers (id, key, author, title, journal, year);
        CREATE TABLE books (id, key, author, title, publisher, year);
        CREATE TABLE conferences (id, key, author, title, booktitle, year);
        CREATE TABLE tags (id, name);
        CREATE TABLE reference_tags (reference_type, reference_id, tag_id);

        INSERT INTO papers VALUES (1, 'p1', 'Author', 'Paper', 'Journal', 2024);
        INSERT INTO books VALUES (2, 'b1', 'Author', 'Book', 'Publisher', 2023);
        INSERT INTO conferences VALUES (3, 'c1', 'Author', 'Conference', 'Proceedings', 2022);
    """)

    def query(sql, params):
        return connection.execute(sql, params).fetchall()

    try:
        with patch("src.search.db.query", side_effect=query):
            references = filter_references(["paper", "book"], "", "", "", "", "A")
    finally:
        connection.close()

    assert {reference["type"] for reference in references} == {"paper", "book"}


def test_filter_references_returns_empty_when_no_types_selected():
    with patch("src.search.db.query") as query:
        references = filter_references([], "", "", "", "", "A")

    assert references == []
    query.assert_not_called()


def test_index_filters_when_only_reference_types_are_selected():
    client = app_module.app.test_client()

    with patch("src.app.filter_references", return_value=[]) as filter_query:
        response = client.get(
            "/",
            query_string=[
                ("filter_submitted", ""),
                ("selected_reference_types", "paper"),
                ("selected_reference_types", "book"),
            ],
        )

    assert response.status_code == 200
    filter_query.assert_called_once_with(["paper", "book"], "", "", "", "", "A")
