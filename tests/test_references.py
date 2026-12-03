from unittest.mock import patch

from src import references


class Row(dict):
    def keys(self):
        return list(super().keys())

def test_paper_generates_bibtex():
    papers = [
        Row(
            id=1,
            key="sample",
            author="John Smith",
            title="A Sample Paper",
            journal="Example Journal",
            year=2020,
            volume="",
            number="",
            pages="",
        )
    ]
    with (
        patch.object(references, "get_papers", return_value=papers),
        patch.object(references, "get_books", return_value=[]),
    ):
        result = references.create_file()

    assert result == (
        "@article{sample,\n"
        "    author = {John Smith},\n"
        "    title = {A Sample Paper},\n"
        "    journal = {Example Journal},\n"
        "    year = {2020},\n"
        "}\n\n"
    )

def test_book_generates_bibtex():
    books = [
        Row(
            id=1,
            key="sample-book",
            author="Jane Doe",
            title="A Sample Book",
            publisher="Example Publisher",
            year=2026,
            address="",
        )
    ]
    with (
        patch.object(references, "get_papers", return_value=[]),
        patch.object(references, "get_books", return_value=books),
    ):
        result = references.create_file()

    assert result == (
        "@book{sample-book,\n"
        "    author = {Jane Doe},\n"
        "    title = {A Sample Book},\n"
        "    publisher = {Example Publisher},\n"
        "    year = {2026},\n"
        "}\n\n"
    )

def test_list_references_formats_output_and_filters_by_type():
    reference = Row(
        id=1,
        ref_type="article",
        key="sample",
        author="John Smith",
        title="A Sample Paper",
        journal="Example Journal",
        year=2007,
    )

    with patch.object(
        references.db, "query", return_value=[reference]
    ) as query:
        result = references.list_references("article")

    assert result == (
        "@article{sample,\n"
        "    author = {John Smith},\n"
        "    title = {A Sample Paper},\n"
        "    journal = {Example Journal},\n"
        "    year = {2007},\n"
        "}\n\n"
    )
    query.assert_called_once_with(
        "SELECT * FROM all_references WHERE ref_type = ?",
        ("article",),
    )
