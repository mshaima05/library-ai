% ============================================
% LIBRARY MANAGEMENT DOMAIN - Knowledge Base
% AI Lab Assignment
% ============================================

% ---------- FACTS: Members ----------
member(alice).
member(bob).
member(carol).
member(david).
member(eve).

% ---------- FACTS: Member Type ----------
member_type(alice, student).
member_type(bob, faculty).
member_type(carol, student).
member_type(david, faculty).
member_type(eve, student).

% ---------- FACTS: Books ----------
book(b001, prolog_programming, 'Ivan Bratko', computer_science).
book(b002, artificial_intelligence, 'Russell Norvig', computer_science).
book(b003, data_structures, 'Mark Weiss', computer_science).
book(b004, operating_systems, 'Galvin', computer_science).
book(b005, discrete_mathematics, 'Rosen', mathematics).
book(b006, calculus, 'Stewart', mathematics).
book(b007, organic_chemistry, 'Morrison Boyd', science).
book(b008, physics_fundamentals, 'Halliday', science).
book(b009, english_literature, 'Norton', arts).
book(b010, history_of_india, 'Bipan Chandra', history).

% ---------- FACTS: Borrowed Books ----------
borrowed(alice, b001, 5).
borrowed(alice, b003, 12).
borrowed(bob,   b002, 3).
borrowed(bob,   b005, 20).
borrowed(carol, b007, 8).
borrowed(carol, b009, 15).
borrowed(david, b004, 2).
borrowed(eve,   b006, 30).
borrowed(eve,   b008, 7).

% ---------- FACTS: Book Availability ----------
available(b002).
available(b010).

% ---------- RULES ----------

% Due days allowed: faculty=30, student=14
due_days(Member, 30) :- member_type(Member, faculty).
due_days(Member, 14) :- member_type(Member, student).

% Overdue: days borrowed > due days
overdue(Member, Book) :-
    borrowed(Member, Book, Days),
    due_days(Member, Allowed),
    Days > Allowed.

% Fine calculation: Rs.2 per overdue day
fine(Member, Book, Fine) :-
    borrowed(Member, Book, Days),
    due_days(Member, Allowed),
    Days > Allowed,
    Fine is (Days - Allowed) * 2.

% No fine
no_fine(Member, Book) :-
    borrowed(Member, Book, Days),
    due_days(Member, Allowed),
    Days =< Allowed.

% Heavy borrower: borrowed more than 1 book
heavy_borrower(Member) :-
    findall(B, borrowed(Member, B, _), Books),
    length(Books, Count),
    Count > 1.

% Book is in computer science
cs_book(BookID) :-
    book(BookID, _, _, computer_science).

% Member has borrowed a cs book
reads_cs(Member) :-
    borrowed(Member, BookID, _),
    cs_book(BookID).

% ---------- EXPERIMENT 2: Quantifiers ----------

% Universal: member has NO overdue books
good_standing(Member) :-
    member(Member),
    \+ overdue(Member, _).

% Existential: at least one overdue book exists
any_overdue :-
    overdue(_, _).

% All borrowed books of a member are within due date
all_on_time(Member) :-
    member(Member),
    \+ (borrowed(Member, Book, _), overdue(Member, Book)).

% ---------- EXPERIMENT 4: Recursion ----------

% Category chain (recursive)
subcategory(computer_science, stem).
subcategory(mathematics, stem).
subcategory(science, stem).
subcategory(stem, academic).
subcategory(arts, non_stem).
subcategory(history, non_stem).
subcategory(non_stem, general).

belongs_to(X, Y) :- subcategory(X, Y).
belongs_to(X, Y) :- subcategory(X, Z), belongs_to(Z, Y).

% Recursive fine accumulation
total_fine(_, [], 0).
total_fine(Member, [Book|Rest], Total) :-
    fine(Member, Book, F),
    total_fine(Member, Rest, RestTotal),
    Total is F + RestTotal, !.
total_fine(Member, [_|Rest], Total) :-
    total_fine(Member, Rest, Total).

% ---------- EXPERIMENT 5: List Operations + Cut ----------

member_book(X, [X|_]).
member_book(X, [_|T]) :- member_book(X, T).

% Borrow status with cut
borrow_status(Member, Book, overdue) :-
    overdue(Member, Book), !.
borrow_status(Member, Book, on_time) :-
    borrowed(Member, Book, _), !.
borrow_status(_, _, not_borrowed).

% Fine category with cut
fine_category(Member, Book, 'Heavy Fine') :-
    fine(Member, Book, F), F > 20, !.
fine_category(Member, Book, 'Moderate Fine') :-
    fine(Member, Book, F), F > 0, !.
fine_category(Member, Book, 'No Fine') :-
    borrowed(Member, Book, _).

% ---------- EXPERIMENT 6: Negation + Arithmetic ----------

no_overdue_member(Member) :-
    member(Member),
    \+ overdue(Member, _).

not_borrowed_cs(Member) :-
    member(Member),
    \+ reads_cs(Member).

total_member_fine(Member, Total) :-
    findall(F, fine(Member, _, F), Fines),
    sumlist(Fines, Total).

books_borrowed_count(Member, Count) :-
    findall(B, borrowed(Member, B, _), Books),
    length(Books, Count).

% ---------- EXPERIMENT 7: Dynamic Predicates ----------

:- dynamic borrowed/3.
:- dynamic member/1.
:- dynamic available/1.

add_member(Name) :- assert(member(Name)).
remove_member(Name) :- retract(member(Name)).
issue_book(Member, BookID, Days) :- assert(borrowed(Member, BookID, Days)).
return_book(Member, BookID) :-
    retract(borrowed(Member, BookID, _)),
    assert(available(BookID)).
