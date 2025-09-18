import sqlite3


def init_db():
    conn = sqlite3.connect("library.db")
    cur = conn.cursor()

    # Create admin table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS admin (
        admin_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    # Create member table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS member (
        member_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    # Create books table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS book (
        book_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT
    )
    """)

    conn.commit()
    conn.close()

# ---------- Admin Functions ----------
def register_admin():
    username = input("Enter new admin username: ")
    password = input("Enter new admin password: ")

    conn = sqlite3.connect("library.db")
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO admin (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        print("Admin registered successfully!")
    except sqlite3.IntegrityError:
        print(" Username already exists.")
    conn.close()

def admin_login():
    username = input("Enter admin username: ")
    password = input("Enter admin password: ")

    conn = sqlite3.connect("library.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM admin WHERE username=? AND password=?", (username, password))
    admin = cur.fetchone()
    conn.close()

    if admin:
        print("\n Admin login successful!\n")
        admin_menu()
    else:
        print(" Invalid admin credentials.\n")

def admin_menu():
    while True:
        print("\n--- Admin Menu ---")
        print("1. Add Book")
        print("2. View Books")
        print("3. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            break
        else:
            print("Invalid choice. Try again.")

def add_book():
    title = input("Enter book title: ")
    author = input("Enter book author: ")

    conn = sqlite3.connect("library.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO book (title, author) VALUES (?, ?)", (title, author))
    conn.commit()
    conn.close()
    print(" Book added successfully!")

def view_books():
    conn = sqlite3.connect("library.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM book")
    books = cur.fetchall()
    conn.close()

    print("\n--- Book List ---")
    for book in books:
        print(f"ID: {book[0]}, Title: {book[1]}, Author: {book[2]}")

# ---------- Member Functions ----------
def register_member():
    username = input("Enter new member username: ")
    password = input("Enter new member password: ")

    conn = sqlite3.connect("library.db")
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO member (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        print("Member registered successfully!")
    except sqlite3.IntegrityError:
        print(" Username already exists.")
    conn.close()

def member_login():
    username = input("Enter member username: ")
    password = input("Enter member password: ")

    conn = sqlite3.connect("library.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM member WHERE username=? AND password=?", (username, password))
    member = cur.fetchone()
    conn.close()

    if member:
        print("\n Member login successful!\n")
        member_menu()
    else:
        print(" Invalid member credentials.\n")

def member_menu():
    while True:
        print("\n--- Member Menu ---")
        print("1. View Books")
        print("2. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            view_books()
        elif choice == "2":
            break
        else:
            print("Invalid choice. Try again.")

# ---------- Main Program ----------
def main():
    init_db()
    while True:
        print("\nLibrary Management System")
        print("1. Register Admin")
        print("2. Admin Login")
        print("3. Register Member")
        print("4. Member Login")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register_admin()
        elif choice == "2":
            admin_login()
        elif choice == "3":
            register_member()
        elif choice == "4":
            member_login()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
