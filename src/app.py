from flask import Flask, render_template, request, redirect, Response
from src.database import create_tables
from src.papers import add_paper, get_papers
from src.books import add_book, get_books
from src.conference import add_conference, get_conferences
from src.references import create_file

app = Flask(__name__)
create_tables()


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/references-menu")
def references_menu():
    return render_template("references_menu.html")


@app.route("/references")
def references():
    papers = get_papers()
    books = get_books()
    conferences = get_conferences()
    return render_template("reference_list.html", papers=papers, books=books, conferences=conferences)

@app.route("/papers")
def papers():
    papers = get_papers()
    return render_template("paper_list.html", papers=papers)

@app.route("/books")
def books():
    books = get_books()
    return render_template("book_list.html", books=books)

@app.route("/conferences")
def conferences():
    conferences = get_conferences()
    return render_template("conference_list.html", conferences=conferences)

@app.route("/new_paper")
def new_paper():
    return render_template("new_paper.html")

@app.route("/new_book")
def new_book():
    return render_template("new_book.html")

@app.route("/new_conference")
def new_conference():
    return render_template("new_reference.html")

@app.route("/new_reference")
def new_reference():
    return render_template("new_reference.html")

@app.route("/add_conference", methods=["POST"])
def add_new_conference():
    key = request.form["key"].strip()
    author = request.form["author"].strip()
    title = request.form["title"].strip()
    booktitle = request.form["booktitle"].strip()
    year = request.form["year"].strip()
    month = request.form["month"].strip()
    editor = request.form["editor"].strip()
    volume = request.form["volume"].strip()
    number = request.form["number"].strip()
    series = request.form["series"].strip()
    pages = request.form["pages"].strip()
    organization = request.form["organization"].strip()
    note = request.form["note"].strip()
    publisher = request.form["publisher"].strip()
    address = request.form["address"].strip()

    if not key or not title or not author:
        return render_template(
            "new_conference.html",
            error="Viiteavain, otsikko ja kirjoittaja ovat pakollisia",
            form=request.form
        )
    if year:
        try:
            year = int(year)
        except ValueError:
            return render_template(
                "new_conference.html",
                error="Vuoden täytyy olla numero",
                form=request.form
            )
        if year < 0:
            return render_template(
                "new_conference.html",
                error="Vuosi ei voi olla negatiivinen",
                form=request.form
            )
        if year > 2026:
            return render_template(
                "new_conference.html",
                error="Vuosi ei voi olla tulevaisuudessa",
                form=request.form
            )

    add_conference(
        key,
        author,
        title,
        booktitle,
        year,
        month,
        editor,
        volume,
        number,
        series,
        pages,
        organization,
        note,
        publisher,
        address
    )
    return redirect("/")

@app.route("/add_book", methods=["POST"])
def add_new_book():
    key = request.form["key"].strip()
    title = request.form["title"].strip()
    author = request.form["author"].strip()
    year = request.form["year"].strip()
    publisher = request.form["publisher"].strip()
    address = request.form["address"].strip()

    if not key or not title or not author or not year:
        return render_template(
            "new_book.html",
            error="Viiteavain, otsikko, kirjoittaja ja julkaisuvuosi ovat pakollisia",
            form=request.form
        )
    try:
        year = int(year)
    except ValueError:
        return render_template(
            "new_book.html",
            error="Vuoden täytyy olla numero",
            form=request.form
        )
    if year < 0:
        return render_template(
            "new_book.html",
            error="Vuosi ei voi olla negatiivinen",
            form=request.form
        )
    if year > 2026:
        return render_template(
            "new_book.html",
            error="Vuosi ei voi olla tulevaisuudessa",
            form=request.form
        )

    add_book(
        key,
        author,
        title,
        publisher,
        year,
        address,
    )
    return redirect("/")

@app.route("/add_paper", methods=["POST"])
def add_new_paper():
    key = request.form["key"].strip()
    author = request.form["author"].strip()
    title = request.form["title"].strip()
    journal = request.form["journal"].strip()
    year = request.form["year"].strip()
    volume = request.form["volume"].strip()
    number = request.form["number"].strip()
    pages = request.form["pages"].strip()

    if not key or not author or not title or not journal or not year:
        return render_template(
            "new_paper.html",
            error="Viiteavain, tekijä, otsikko, julkaisu ja julkaisuvuosi ovat pakollisia",
            form=request.form
        )
    try:
        year = int(year)
        if volume:
            volume = int(volume)
        if number:
            number = int(number)
    except ValueError:
        return render_template(
            "new_paper.html",
            error="Vuoden, vuosikerran ja numeron täytyy olla numeroita",
            form=request.form
        )
    if year < 0:
        return render_template(
            "new_paper.html",
            error="Vuosi ei voi olla negatiivinen",
            form=request.form
        )
    if year > 2026:
        return render_template(
            "new_paper.html",
            error="Vuosi ei voi olla tulevaisuudessa",
            form=request.form
        )

    add_paper(
        key,
        author,
        title,
        journal,
        year,
        volume,
        number,
        pages,
    )
    return redirect("/")

@app.route("/add_reference", methods=["POST"])
def add_new_reference():
    #paper ja yhteiset kentät
    choice = request.form["choice"].strip()
    key = request.form["key"].strip()
    author = request.form["author"].strip()
    title = request.form["title"].strip()
    journal = request.form["journal"].strip()
    year = request.form["year"].strip()
    volume = request.form["volume"].strip()
    number = request.form["number"].strip()
    pages = request.form["pages"].strip()

    #conference
    booktitle = request.form["booktitle"].strip()
    month = request.form["month"].strip()
    editor = request.form["editor"].strip()
    series = request.form["series"].strip()
    organization = request.form["organization"].strip()
    note = request.form["note"].strip()
    
    #book
    publisher = request.form["publisher"].strip()
    address = request.form["address"].strip()
    print(choice, key, author, title, journal, year, volume, number, pages, booktitle, month, editor, series, organization, note, publisher, address)



    # return redirect("/")
    #paper
    if choice == "paper":
        if not key or not author or not title or not journal or not year:
            return render_template(
                "new_paper.html",
                error="Viiteavain, tekijä, otsikko, julkaisu ja julkaisuvuosi ovat pakollisia",
                form=request.form
            )
        try:
            year = int(year)
            if volume:
                volume = int(volume)
            if number:
                number = int(number)
        except ValueError:
            return render_template(
                "new_paper.html",
                error="Vuoden, vuosikerran ja numeron täytyy olla numeroita",
                form=request.form
            )
        if year < 0:
            return render_template(
                "new_paper.html",
                error="Vuosi ei voi olla negatiivinen",
                form=request.form
            )
        if year > 2026:
            return render_template(
                "new_paper.html",
                error="Vuosi ei voi olla tulevaisuudessa",
                form=request.form
            )

        add_paper(
            key,
            author,
            title,
            journal,
            year,
            volume,
            number,
            pages,
        )
    #book
    elif choice == "book":
        if not key or not title or not author or not year:
            return render_template(
                "new_book.html",
                error="Viiteavain, otsikko, kirjoittaja ja julkaisuvuosi ovat pakollisia",
                form=request.form
            )
        try:
            year = int(year)
        except ValueError:
            return render_template(
                "new_book.html",
                error="Vuoden täytyy olla numero",
                form=request.form
            )
        if year < 0:
            return render_template(
                "new_book.html",
                error="Vuosi ei voi olla negatiivinen",
                form=request.form
            )
        if year > 2026:
            return render_template(
                "new_book.html",
                error="Vuosi ei voi olla tulevaisuudessa",
                form=request.form
            )

        add_book(
            key,
            author,
            title,
            publisher,
            year,
            address,
        )
    #conference
    elif choice == "conference":
        if not key or not title or not author:
            return render_template(
                "new_conference.html",
                error="Viiteavain, otsikko ja kirjoittaja ovat pakollisia",
                form=request.form
            )
        if year:
            try:
                year = int(year)
            except ValueError:
                return render_template(
                    "new_conference.html",
                    error="Vuoden täytyy olla numero",
                    form=request.form
                )
            if year < 0:
                return render_template(
                    "new_conference.html",
                    error="Vuosi ei voi olla negatiivinen",
                    form=request.form
                )
            if year > 2026:
                return render_template(
                    "new_conference.html",
                    error="Vuosi ei voi olla tulevaisuudessa",
                    form=request.form
                )

        add_conference(
            key,
            author,
            title,
            booktitle,
            year,
            month,
            editor,
            volume,
            number,
            series,
            pages,
            organization,
            note,
            publisher,
            address
        )
    return redirect("/")

@app.route("/bibtex")
def bibtex():
    papers = get_papers()
    books = get_books()
    return render_template("bibtex.html", papers=papers, books=books)

@app.route("/references.bib", methods=["GET", "POST"])
def create_bibtex_file():
    if request.method == "POST":
        selected_references = request.form.getlist("selected_references")

        if not selected_references:
            return "Ei valittuja viitteitä.", 400

        paper_ids = []
        book_ids = []

        for selected_reference in selected_references:
            try:
                reference_type, reference_id = selected_reference.split(":", 1)
                reference_id = int(reference_id)
            except (TypeError, ValueError):
                continue

            if reference_type == "paper":
                paper_ids.append(reference_id)
            elif reference_type == "book":
                book_ids.append(reference_id)

        if not paper_ids and not book_ids:
            return "Ei valittuja viitteitä.", 400

        references = create_file(paper_ids=paper_ids, book_ids=book_ids)
    else:
        references = create_file()

    return Response(
        references,
        mimetype="application/x-bibtex",
        headers={"Content-Disposition": "attachment; filename=references.bib"}
    )
  
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)