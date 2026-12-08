from src.papers import get_papers
from src.books import get_books
from src.conference import get_conferences
from src import db

def list_references(type=None):
    if type:
        sql = "SELECT * FROM all_references WHERE ref_type = ?"
        references_sql = db.query(sql, (type,))
    else:
        sql = "SELECT * FROM all_references ORDER BY ref_type"
        references_sql = db.query(sql)
    references = ""

    for reference in references_sql:
            references += f"@{reference["ref_type"]}{{{reference["key"]},\n"
            for value in reference.keys()[3:]:
                if reference[value]:
                     references += f"    {value} = {{{reference[value]}}},\n"
            references += f"}}\n\n"

    return references

def create_file(paper_ids=None, book_ids=None, conference_ids=None):
    papers = get_papers()
    books = get_books()
    conferences = get_conferences()
    references = ""

    for paper in papers:
        if paper_ids is not None and paper["id"] not in paper_ids:
            continue
        references += f"@article{{{paper["key"]},\n"
        for value in paper.keys()[2:]:
            if paper[value]:
                references += f"    {value} = {{{paper[value]}}},\n"
        references += f"}}\n\n"

    for book in books:
        if book_ids is not None and book["id"] not in book_ids:
            continue
        references += f"@book{{{book["key"]},\n"
        for value in book.keys()[2:]:
            if book[value]:
                references += f"    {value} = {{{book[value]}}},\n"
        references += "}\n\n"

    for conference in conferences:
        if conference_ids is not None and conference["id"] not in conference_ids:
            continue
        references += f"@conference{{{conference['key']},\n"
        for value in conference.keys()[2:]:
            if conference[value]:
                references += f"    {value} = {{{conference[value]}}},\n"
        references += "}\n\n"

    return references