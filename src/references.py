from src.papers import get_papers
from src.books import get_books

def create_file(paper_ids=None, book_ids=None):
    papers = get_papers()
    books = get_books()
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

    return references