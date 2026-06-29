# AI Lab Assignment – Library Management Domain
## Prolog + Python + Flask | All 7 Experiments

### Setup

1. Install SWI-Prolog
   - Ubuntu: sudo apt install swi-prolog
   - Windows: https://www.swi-prolog.org/

2. Install Python packages
   pip install flask pyswip matplotlib networkx

3. Run the app
   python app.py
   Open: http://127.0.0.1:5000

4. Generate charts (optional)
   python visualize.py

### Files
  library.pl       Prolog knowledge base
  app.py           Flask web app (all 7 experiments)
  visualize.py     Matplotlib charts
  templates/       HTML pages for each experiment
  static/          Generated chart images

### Experiments
  1  Facts, Rules & Queries     Books, members, borrowed records, fines
  2  Quantifiers                Universal & existential over borrowers
  3  Unification                Match books by genre
  4  Recursion & Backtracking   Book category chains
  5  List Operations + Cut      Borrow status and fine categories
  6  Negation & Arithmetic      Overdue analysis, total fines
  7  Dynamic Predicates         Issue and return books live

### Domain Facts
  Members  : alice, bob, carol, david, eve
  Books    : 10 books across 5 genres
  Fine Rule: Rs.2 per overdue day (student limit=14 days, faculty=30 days)
