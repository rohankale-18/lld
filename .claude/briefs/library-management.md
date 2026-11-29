# Interviewer brief: library-management

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Books have many physical copies; members borrow copies
- Search by title/author/subject
- Max 5 books per member, 14-day loan, fine per late day
- Librarian adds/removes books and members
- Members can reserve a book that is fully checked out and get notified when it's back

## Core flows to implement
- checkout(member, copy), return(copy) with fine
- search(query)
- reserve(member, book) and notify on return

## Expected entities
Library, Book (metadata), BookCopy/BookItem (barcode, status), Member, Librarian, Loan, Reservation, FineCalculator, SearchIndex/Catalog, Notifier

## What a strong design does
- Book vs BookCopy distinction is the key modelling insight
- Loan is its own entity (member, copy, dates)
- Fine policy is a Strategy
- Reservation notification via Observer / injected Notifier
- Search behind an interface (by title/author etc.)

## Follow-ups (pick 1-3, hardest last)
- Different loan rules for student vs faculty members
- Notify via SMS and email
- Renewals
- Multiple branches

## Common pitfalls to watch for
- Book has a quantity field instead of copies
- Member class computing its own fines and searching the catalog
- Inheritance Student : Member with overridden limits instead of a policy
