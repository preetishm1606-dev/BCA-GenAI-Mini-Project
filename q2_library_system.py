catalog = {}

borrowed_books = []

members = set()


def add_book(catalog, book_id, title, author, year):
    catalog[book_id] = (title, author, year)


def borrow_book(catalog, borrowed_books, book_id):

    if book_id in catalog and book_id not in borrowed_books:

        borrowed_books.append(book_id)

        print("Book borrowed")

    else:

        print("Book unavailable")


def return_book(borrowed_books, book_id):

    if book_id in borrowed_books:

        borrowed_books.remove(book_id)

        print("Book returned")


def register_member(members, member_id):

    members.add(member_id)


def show_available(catalog, borrowed_books):

    print("\nAvailable Books")

    for book_id in catalog:

        if book_id not in borrowed_books:

            print(book_id, catalog[book_id])


def main():

    add_book(catalog, 101, "Python Basics", "ABC", 2021)

    add_book(catalog, 102, "Data Science", "XYZ", 2022)

    add_book(catalog, 103, "Machine Learning", "PQR", 2023)

    add_book(catalog, 104, "Artificial Intelligence", "LMN", 2024)

    register_member(members, 1)

    register_member(members, 2)

    register_member(members, 2)

    register_member(members, 3)

    borrow_book(catalog, borrowed_books, 101)

    borrow_book(catalog, borrowed_books, 103)

    return_book(borrowed_books, 101)

    show_available(catalog, borrowed_books)


main()