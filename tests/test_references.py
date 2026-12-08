from unittest.mock import patch

from src import references
from src import app as app_module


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
        patch.object(references, "get_conferences", return_value=[]),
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
        patch.object(references, "get_conferences", return_value=[]),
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

def test_conference_generates_bibtex_and_filters_by_id():
    conferences = [
        Row(
            id=3,
            key="sample-conference",
            author="Alice Example",
            title="A Conference Paper",
            booktitle="Example Proceedings",
            year=2024,
            month="June",
            editor="Bob Example",
            volume="2",
            number="",
            series="Examples",
            pages="10--20",
            organization="Example Organization",
            note="",
            publisher="Example Publisher",
            address="Example City",
        ),
        Row(
            id=4,
            key="not-selected",
            author="Other Author",
            title="Other Paper",
            booktitle="Other Proceedings",
            year=2023,
            month="",
            editor="",
            volume="",
            number="",
            series="",
            pages="",
            organization="",
            note="",
            publisher="",
            address="",
        ),
    ]
    with (
        patch.object(references, "get_papers", return_value=[]),
        patch.object(references, "get_books", return_value=[]),
        patch.object(references, "get_conferences", return_value=conferences),
    ):
        result = references.create_file(conference_ids=[3])

    assert result == (
        "@conference{sample-conference,\n"
        "    author = {Alice Example},\n"
        "    title = {A Conference Paper},\n"
        "    booktitle = {Example Proceedings},\n"
        "    year = {2024},\n"
        "    month = {June},\n"
        "    editor = {Bob Example},\n"
        "    volume = {2},\n"
        "    series = {Examples},\n"
        "    pages = {10--20},\n"
        "    organization = {Example Organization},\n"
        "    publisher = {Example Publisher},\n"
        "    address = {Example City},\n"
        "}\n\n"
    )

def test_conference_is_available_for_preview_and_selected_export():
    conference = Row(
        id=3,
        key="sample-conference",
        author="Alice Example",
        title="A Conference Paper",
        booktitle="Example Proceedings",
        year=2024,
        month="June",
        editor="",
        volume="",
        number="",
        series="",
        pages="",
        organization="",
        note="",
        publisher="",
        address="",
    )
    client = app_module.app.test_client()

    with (
        patch.object(app_module, "get_papers", return_value=[]),
        patch.object(app_module, "get_books", return_value=[]),
        patch.object(app_module, "get_conferences", return_value=[conference]),
    ):
        preview = client.get("/bibtex")
        reference_list = client.get("/references")
        conference_list = client.get("/conferences")

    assert preview.status_code == 200
    assert b"@conference&#123;sample-conference" in preview.data
    assert b'value="conference:3"' in preview.data
    assert reference_list.status_code == 200
    assert b'value="conference:3"' in reference_list.data
    assert conference_list.status_code == 200
    assert b"A Conference Paper" in conference_list.data

    with patch.object(
        app_module, "create_file", return_value="@conference{sample-conference}"
    ) as create_file:
        response = client.post(
            "/references.bib",
            data={"selected_references": "conference:3"},
        )

    assert response.status_code == 200
    assert response.data == b"@conference{sample-conference}"
    create_file.assert_called_once_with(
        paper_ids=[],
        book_ids=[],
        conference_ids=[3],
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
