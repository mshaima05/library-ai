from flask import Flask, render_template, request, jsonify
from pyswip import Prolog

app = Flask(__name__)
prolog = Prolog()
prolog.consult("library.pl")

def query(q):
    try:
        return list(prolog.query(q))
    except Exception as e:
        return [{"error": str(e)}]

# ── Home ──────────────────────────────────────
@app.route("/")
def home():
    return render_template("home.html")

# ── Experiment 1: Facts, Rules, Queries ───────
@app.route("/exp1")
def exp1():
    members  = [r["M"] for r in query("member(M)")]
    books    = query("book(ID, Title, Author, Genre)")
    borrowed = query("borrowed(M, B, Days)")
    fines    = query("fine(M, B, F)")
    return render_template("exp1.html",
        members=members, books=books, borrowed=borrowed, fines=fines)

@app.route("/exp1/query", methods=["POST"])
def exp1_query():
    member = request.json.get("member", "").lower()
    results = query(f"borrowed({member}, B, Days)")
    out = []
    for r in results:
        book_r = query(f"book({r['B']}, Title, Author, Genre)")
        fine_r = query(f"fine({member}, {r['B']}, F)")
        out.append({
            "book_id": r["B"],
            "days": r["Days"],
            "title": book_r[0]["Title"] if book_r else "Unknown",
            "fine": fine_r[0]["F"] if fine_r else 0
        })
    return jsonify(out)

# ── Experiment 2: Quantifiers ─────────────────
@app.route("/exp2")
def exp2():
    good      = [r["Member"] for r in query("good_standing(Member)")]
    any_od    = bool(query("any_overdue"))
    all_time  = [r["Member"] for r in query("all_on_time(Member)")]
    heavy     = [r["Member"] for r in query("heavy_borrower(Member)")]
    return render_template("exp2.html",
        good=good, any_od=any_od, all_time=all_time, heavy=heavy)

# ── Experiment 3: Unification ─────────────────
@app.route("/exp3")
def exp3():
    return render_template("exp3.html")

@app.route("/exp3/unify", methods=["POST"])
def exp3_unify():
    genre = request.json.get("genre", "computer_science")
    results = query(f"book(ID, Title, Author, {genre})")
    steps = []
    for r in results:
        steps.append({
            "book_id": r["ID"],
            "title":   r["Title"],
            "author":  r["Author"],
            "unification": f"book(ID, Title, Author, {genre}) → ID={r['ID']}, Title={r['Title']}"
        })
    return jsonify(steps)

# ── Experiment 4: Recursion ───────────────────
@app.route("/exp4")
def exp4():
    chains = [{"from": r["X"], "to": r["Y"]} for r in query("belongs_to(X, Y)")]
    return render_template("exp4.html", chains=chains)

# ── Experiment 5: List + Cut ──────────────────
@app.route("/exp5")
def exp5():
    statuses = query("borrow_status(M, B, Status)")
    cats     = query("fine_category(M, B, Cat)")
    return render_template("exp5.html", statuses=statuses, cats=cats)

@app.route("/exp5/status", methods=["POST"])
def exp5_status():
    member = request.json.get("member", "").lower()
    book   = request.json.get("book", "").lower()
    result = query(f"borrow_status({member}, {book}, Status)")
    fine_r = query(f"fine_category({member}, {book}, Cat)")
    return jsonify({
        "status":   result[0]["Status"] if result else "not_borrowed",
        "category": fine_r[0]["Cat"]    if fine_r else "No Fine"
    })

# ── Experiment 6: Negation & Arithmetic ───────
@app.route("/exp6")
def exp6():
    no_od    = [r["Member"] for r in query("no_overdue_member(Member)")]
    not_cs   = [r["Member"] for r in query("not_borrowed_cs(Member)")]
    totals   = []
    for r in query("member(M)"):
        t = query(f"total_member_fine({r['M']}, Total)")
        c = query(f"books_borrowed_count({r['M']}, Count)")
        totals.append({
            "member": r["M"],
            "total_fine": t[0]["Total"] if t else 0,
            "books": c[0]["Count"] if c else 0
        })
    return render_template("exp6.html", no_od=no_od, not_cs=not_cs, totals=totals)

# ── Experiment 7: Dynamic Predicates ──────────
@app.route("/exp7")
def exp7():
    members = [r["M"] for r in query("member(M)")]
    return render_template("exp7.html", members=members)

@app.route("/exp7/add_member", methods=["POST"])
def add_member():
    name = request.json.get("name", "").lower()
    list(prolog.query(f"add_member({name})"))
    return jsonify({"message": f"Member '{name}' added successfully."})

@app.route("/exp7/issue_book", methods=["POST"])
def issue_book():
    data   = request.json
    member = data.get("member","").lower()
    book   = data.get("book","").lower()
    days   = data.get("days", 1)
    list(prolog.query(f"issue_book({member}, {book}, {days})"))
    return jsonify({"message": f"Book '{book}' issued to '{member}' for {days} days."})

@app.route("/exp7/return_book", methods=["POST"])
def return_book():
    data   = request.json
    member = data.get("member","").lower()
    book   = data.get("book","").lower()
    list(prolog.query(f"return_book({member}, {book})"))
    return jsonify({"message": f"Book '{book}' returned by '{member}'."})

@app.route("/exp7/members")
def get_members():
    return jsonify([r["M"] for r in query("member(M)")])

if __name__ == "__main__":
    app.run(debug=True)
