from flask import Flask, render_template, request, redirect, Response
from flask import abort
from src.database import create_tables, reset_database
from src.papers import add_paper, get_papers, get_paper, remove_paper
from src.books import add_book, get_books, get_book, remove_book
from src.conference import add_conference, get_conferences, get_conference, remove_conference
from src.references import create_file
from src.search import filter_references, search_references
from src.tags import add_tag_to_reference, get_reference_tags

app = Flask(__name__)
create_tables()


@app.route("/")
def index():
    search_term = request.args.get("search", "").strip()

    filter_submitted = "filter_submitted" in request.args
    selected_types = request.args.getlist("selected_reference_types")
    title = request.args.get("title", "").strip()
    author = request.args.get("author", "").strip()
    year = request.args.get("year", "").strip()
    tags = request.args.get("tags", "").strip()
    sort_order = request.args.get("aakkos-jarjestys", "A")

    papers=[]
    books=[]
    conferences=[]
    
    if search_term:
        references = search_references(search_term)
        papers = [ref for ref in references if ref["type"] == "paper"]
        books = [ref for ref in references if ref["type"] == "book"]
        conferences = [ref for ref in references if ref["type"] == "conference"]
    elif filter_submitted:
        references = filter_references(selected_types, title, author, year, tags, sort_order)
        papers = [ref for ref in references if ref["type"] == "paper"]
        books = [ref for ref in references if ref["type"] == "book"]
        conferences = [ref for ref in references if ref["type"] == "conference"]
    else:
        papers = get_papers()
        books = get_books()
        conferences = get_conferences()

    return render_template("index.html", papers=papers, books=books, conferences=conferences, search_term=search_term)



# Poista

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

# Poista ^^^^^^


@app.route("/new_paper")
def new_paper():
    return render_template("new_reference.html", selected_type="paper")

@app.route("/new_book")
def new_book():
    return render_template("new_reference.html", selected_type="book")

@app.route("/new_conference")
def new_conference():
    return render_template("new_reference.html", selected_type="conference")

@app.route("/add_reference", methods=["POST"])
def add_new_reference():
    #paper ja yhteiset kentät
    choice = request.form["choice"].strip()
    tag_names = request.form.get("tag_names", "").split(",")
    tag_names = [tag.strip() for tag in tag_names if tag.strip()]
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
                "new_reference.html",
                error="Vuoden, vuosikerran ja numeron täytyy olla numeroita",
                form=request.form
            )
        if year < 0:
            return render_template(
                "new_reference.html",
                error="Vuosi ei voi olla negatiivinen",
                form=request.form
            )
        if year > 2026:
            return render_template(
                "new_reference.html",
                error="Vuosi ei voi olla tulevaisuudessa",
                form=request.form
            )

        reference_id=add_paper(
            key,
            author,
            title,
            journal,
            year,
            volume,
            number,
            pages,
        )

        for tag_name in tag_names:
            add_tag_to_reference("paper", reference_id, tag_name)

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
                "new_reference.html",
                error="Vuoden täytyy olla numero",
                form=request.form
            )
        if year < 0:
            return render_template(
                "new_reference.html",
                error="Vuosi ei voi olla negatiivinen",
                form=request.form
            )
        if year > 2026:
            return render_template(
                "new_reference.html",
                error="Vuosi ei voi olla tulevaisuudessa",
                form=request.form
            )

        reference_id=add_book(
            key,
            author,
            title,
            publisher,
            year,
            address,
        )

        for tag_name in tag_names:
            add_tag_to_reference("book", reference_id, tag_name)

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
                    "new_reference.html",
                    error="Vuoden täytyy olla numero",
                    form=request.form
                )
            if year < 0:
                return render_template(
                    "new_reference.html",
                    error="Vuosi ei voi olla negatiivinen",
                    form=request.form
                )
            if year > 2026:
                return render_template(
                    "new_reference.html",
                    error="Vuosi ei voi olla tulevaisuudessa",
                    form=request.form
                )

        reference_id=add_conference(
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
        for tag_name in tag_names:
            add_tag_to_reference("conference", reference_id, tag_name)

    return redirect("/")

@app.route("/remove_references", methods=["POST"])
def remove_references():
    if request.method == "POST":
        selected_references = request.form.getlist("selected_references")
        for selected_reference in selected_references:
            try:
                reference_type, reference_id = selected_reference.split(":", 1)
                reference_id = int(reference_id)
            except (TypeError, ValueError):
                continue

            if reference_type == "paper":
                remove_paper(reference_id)
            elif reference_type == "book":
                remove_book(reference_id)
            elif reference_type == "conference":
                remove_conference(reference_id)
    
    return redirect("/")

@app.route("/bibtex")
def bibtex():
    papers = get_papers()
    books = get_books()
    conferences = get_conferences()
    return render_template("bibtex.html", papers=papers, books=books, conferences=conferences,)

@app.route("/references.bib", methods=["GET", "POST"])
def create_bibtex_file():
    if request.method == "POST":
        selected_references = request.form.getlist("selected_references")
    

        if not selected_references:
            return "Ei valittuja viitteitä.", 400

        paper_ids = []
        book_ids = []
        conference_ids = []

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
            elif reference_type == "conference":
                conference_ids.append(reference_id)

        if not paper_ids and not book_ids and not conference_ids:
            return "Ei valittuja viitteitä.", 400

        references = create_file(
            paper_ids=paper_ids,
            book_ids=book_ids,
            conference_ids=conference_ids,
        )
    else:
        references = create_file()

    return Response(
        references,
        mimetype="application/x-bibtex",
        headers={"Content-Disposition": "attachment; filename=references.bib"}
    )

@app.route("/reset-database", methods=["GET"])
def reset_database_route():
    reset_database()
    return redirect("/")

@app.route("/remove/<string:reference_type>/<int:reference_id>", methods=["POST"])
def remove_reference(reference_type, reference_id):
    #route = request.form.get("route")

    if request.method == "POST":
        if reference_type == "paper":
            remove_paper(reference_id)
        elif reference_type == "book":
            remove_book(reference_id)
        elif reference_type == "conference":
            remove_conference(reference_id)

    return redirect(f"/") #(f"/{route}")


@app.route("/reference/<string:reference_type>/<int:reference_id>")
def show_reference(reference_type, reference_id):
    if reference_type == "paper":
        reference = get_paper(reference_id)
    elif reference_type == "book":
        reference = get_book(reference_id)
    elif reference_type == "conference":
        reference = get_conference(reference_id)
    else:
        abort(404)

    if reference is None:
        abort(404)

    tags = get_reference_tags(reference_type, reference_id)

    return render_template("reference.html", reference=reference, reference_type=reference_type, tags=tags)



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
