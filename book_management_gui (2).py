

# Utility function to add a user directly (for demonstration or admin use)
def add_user(username, password):
    conn, cur = connect()
    try:
        cur.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
        conn.commit()
        print(f"User '{username}' added successfully.")
    except mysql.connector.errors.IntegrityError:
        print(f"User '{username}' already exists.")
    finally:
        conn.close()

import mysql.connector
from tkinter import *
from tkinter import messagebox

# ==================== Database Functions ====================

def connect():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",  # Change as needed
        password="12345",  # Updated password
        database="book_management"
    )
    cur = conn.cursor()
    # Create books table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INT AUTO_INCREMENT PRIMARY KEY,
        title VARCHAR(255) NOT NULL,
        author VARCHAR(255) NOT NULL,
        year INT,
        isbn VARCHAR(255)
    )
    """)
    # Create users table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(50) UNIQUE NOT NULL,
        password VARCHAR(255) NOT NULL
    )
    """)
    # Insert default admin if not exists
    cur.execute("SELECT * FROM users WHERE username=%s", ("admin",))
    if not cur.fetchone():
        cur.execute("INSERT INTO users (username, password) VALUES (%s, %s)", ("admin", "admin"))
    conn.commit()
    return conn, cur

def insert(title, author, year, isbn):
    conn, cur = connect()
    cur.execute("INSERT INTO books (title, author, year, isbn) VALUES (%s, %s, %s, %s)",
                (title, author, year, isbn))
    conn.commit()
    conn.close()
    view()

def view():
    conn, cur = connect()
    cur.execute("SELECT * FROM books")
    rows = cur.fetchall()
    conn.close()
    listbox.delete(0, END)
    for row in rows:
        listbox.insert(END, "  ".join(map(str, row)))

def search(title="", author="", year="", isbn=""):
    conn, cur = connect()
    cur.execute("""
        SELECT * FROM books WHERE
        title LIKE %s OR author LIKE %s OR year LIKE %s OR isbn LIKE %s
    """, (f"%{title}%", f"%{author}%", f"%{year}%", f"%{isbn}%"))
    rows = cur.fetchall()
    conn.close()
    listbox.delete(0, END)
    for row in rows:
        listbox.insert(END, "  ".join(map(str, row)))

def delete():
    try:
        selected_id = selected_tuple[0]
    except:
        messagebox.showwarning("Warning", "Select a book to delete.")
        return
    conn, cur = connect()
    cur.execute("DELETE FROM books WHERE id=%s", (selected_id,))
    conn.commit()
    conn.close()
    view()

def update():
    try:
        selected_id = selected_tuple[0]
    except:
        messagebox.showwarning("Warning", "Select a book to update.")
        return
    conn, cur = connect()
    cur.execute("""
        UPDATE books SET title=%s, author=%s, year=%s, isbn=%s WHERE id=%s
    """, (title_text.get(), author_text.get(), year_text.get(), isbn_text.get(), selected_id))
    conn.commit()
    conn.close()
    view()

# ==================== GUI Functions ====================

def get_selected(event):
    global selected_tuple
    if listbox.curselection():
        index = listbox.curselection()[0]
        selected_tuple = listbox.get(index)
        entry_title.delete(0, END)
        entry_title.insert(END, selected_tuple[1])
        entry_author.delete(0, END)
        entry_author.insert(END, selected_tuple[2])
        entry_year.delete(0, END)
        entry_year.insert(END, selected_tuple[3])
        entry_isbn.delete(0, END)
        entry_isbn.insert(END, selected_tuple[4])

def clear_entries():
    entry_title.delete(0, END)
    entry_author.delete(0, END)
    entry_year.delete(0, END)
    entry_isbn.delete(0, END)

# ==================== GUI Layout ====================


# Modern color scheme
BG_COLOR = "#f4f6fb"
FRAME_COLOR = "#e0e7ef"
BTN_COLOR = "#4f8cff"
BTN_TEXT = "#fff"
LABEL_COLOR = "#22223b"
TITLE_COLOR = "#3a5a40"

# ========== Login Window ========== #
def show_login():
    login_win = Tk()
    login_win.title("Login - Book Management System")
    login_win.geometry("350x220")
    login_win.resizable(False, False)
    login_win.configure(bg=BG_COLOR)

    Label(login_win, text="Login", font=("Segoe UI", 18, "bold"), fg=TITLE_COLOR, bg=BG_COLOR).pack(pady=(18, 10))

    frame = Frame(login_win, bg=BG_COLOR)
    frame.pack(pady=5)
    Label(frame, text="Username:", font=("Segoe UI", 11), bg=BG_COLOR, fg=LABEL_COLOR).grid(row=0, column=0, padx=8, pady=8, sticky="e")
    Label(frame, text="Password:", font=("Segoe UI", 11), bg=BG_COLOR, fg=LABEL_COLOR).grid(row=1, column=0, padx=8, pady=8, sticky="e")

    username_var = StringVar()
    password_var = StringVar()
    Entry(frame, textvariable=username_var, font=("Segoe UI", 11), width=18).grid(row=0, column=1, padx=8, pady=8)
    Entry(frame, textvariable=password_var, font=("Segoe UI", 11), width=18, show="*").grid(row=1, column=1, padx=8, pady=8)

    def try_login():
        user = username_var.get()
        pw = password_var.get()
        conn, cur = connect()
        cur.execute("SELECT * FROM users WHERE username=%s AND password=%s", (user, pw))
        if cur.fetchone():
            login_win.destroy()
            show_main_window()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")
        conn.close()

    def show_signup():
        signup_win = Toplevel(login_win)
        signup_win.title("Sign Up")
        signup_win.geometry("350x250")
        signup_win.resizable(False, False)
        signup_win.configure(bg=BG_COLOR)

        Label(signup_win, text="Sign Up", font=("Segoe UI", 16, "bold"), fg=TITLE_COLOR, bg=BG_COLOR).pack(pady=(18, 10))
        frame = Frame(signup_win, bg=BG_COLOR)
        frame.pack(pady=5)
        Label(frame, text="Username:", font=("Segoe UI", 11), bg=BG_COLOR, fg=LABEL_COLOR).grid(row=0, column=0, padx=8, pady=8, sticky="e")
        Label(frame, text="Password:", font=("Segoe UI", 11), bg=BG_COLOR, fg=LABEL_COLOR).grid(row=1, column=0, padx=8, pady=8, sticky="e")
        Label(frame, text="Confirm Password:", font=("Segoe UI", 11), bg=BG_COLOR, fg=LABEL_COLOR).grid(row=2, column=0, padx=8, pady=8, sticky="e")

        su_username = StringVar()
        su_password = StringVar()
        su_confirm = StringVar()
        Entry(frame, textvariable=su_username, font=("Segoe UI", 11), width=18).grid(row=0, column=1, padx=8, pady=8)
        Entry(frame, textvariable=su_password, font=("Segoe UI", 11), width=18, show="*").grid(row=1, column=1, padx=8, pady=8)
        Entry(frame, textvariable=su_confirm, font=("Segoe UI", 11), width=18, show="*").grid(row=2, column=1, padx=8, pady=8)

        def try_signup():
            user = su_username.get().strip()
            pw = su_password.get()
            confirm = su_confirm.get()
            if not user or not pw:
                messagebox.showerror("Error", "Username and password required.")
                return
            if pw != confirm:
                messagebox.showerror("Error", "Passwords do not match.")
                return
            conn, cur = connect()
            try:
                cur.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (user, pw))
                conn.commit()
                messagebox.showinfo("Success", "Account created! You can now log in.")
                signup_win.destroy()
            except mysql.connector.errors.IntegrityError:
                messagebox.showerror("Error", "Username already exists.")
            finally:
                conn.close()

        Button(signup_win, text="Sign Up", font=("Segoe UI", 11, "bold"), bg=BTN_COLOR, fg=BTN_TEXT, width=12, command=try_signup).pack(pady=10)

    Button(login_win, text="Login", font=("Segoe UI", 11, "bold"), bg=BTN_COLOR, fg=BTN_TEXT, width=12, command=try_login).pack(pady=(10,2))
    Button(login_win, text="Sign Up", font=("Segoe UI", 10), bg="#43aa8b", fg="#fff", width=12, command=show_signup).pack(pady=(2,10))
    login_win.mainloop()

# ========== Main App Window ========== #
def show_main_window():
    global window, title_text, entry_title, author_text, entry_author, year_text, entry_year, isbn_text, entry_isbn, listbox, btn_frame

    window = Tk()
    window.title("📚 Book Management System")
    window.geometry("700x400")
    window.resizable(False, False)
    window.configure(bg=BG_COLOR)

    # Title Banner
    title_frame = Frame(window, bg=BG_COLOR)
    title_frame.grid(row=0, column=0, columnspan=5, pady=(10, 0))
    Label(title_frame, text="📚 Book Management System", font=("Segoe UI", 22, "bold"), fg=TITLE_COLOR, bg=BG_COLOR).pack()

    # Input Frame
    input_frame = Frame(window, bg=FRAME_COLOR, bd=2, relief=GROOVE)
    input_frame.grid(row=1, column=0, columnspan=5, padx=15, pady=10, sticky="ew")

    # Labels
    Label(input_frame, text="Title", bg=FRAME_COLOR, fg=LABEL_COLOR, font=("Segoe UI", 11, "bold")).grid(row=0, column=0, padx=10, pady=8)
    Label(input_frame, text="Author", bg=FRAME_COLOR, fg=LABEL_COLOR, font=("Segoe UI", 11, "bold")).grid(row=0, column=2, padx=10, pady=8)
    Label(input_frame, text="Year", bg=FRAME_COLOR, fg=LABEL_COLOR, font=("Segoe UI", 11, "bold")).grid(row=1, column=0, padx=10, pady=8)
    Label(input_frame, text="ISBN", bg=FRAME_COLOR, fg=LABEL_COLOR, font=("Segoe UI", 11, "bold")).grid(row=1, column=2, padx=10, pady=8)

    # Entry Fields
    title_text = StringVar()
    entry_title = Entry(input_frame, textvariable=title_text, width=25, font=("Segoe UI", 10))
    entry_title.grid(row=0, column=1, padx=5, pady=8)

    author_text = StringVar()
    entry_author = Entry(input_frame, textvariable=author_text, width=25, font=("Segoe UI", 10))
    entry_author.grid(row=0, column=3, padx=5, pady=8)

    year_text = StringVar()
    entry_year = Entry(input_frame, textvariable=year_text, width=25, font=("Segoe UI", 10))
    entry_year.grid(row=1, column=1, padx=5, pady=8)

    isbn_text = StringVar()
    entry_isbn = Entry(input_frame, textvariable=isbn_text, width=25, font=("Segoe UI", 10))
    entry_isbn.grid(row=1, column=3, padx=5, pady=8)

    # Add Search and Add Book buttons to input area
    search_input_btn = Button(
        input_frame,
        text="🔍 Search",
        font=("Segoe UI", 10, "bold"),
        bg="#4f8cff",
        fg="#fff",
        activebackground="#3566b8",
        activeforeground="#fff",
        bd=0,
        cursor="hand2",
        width=12,
        command=lambda: search(title_text.get(), author_text.get(), year_text.get(), isbn_text.get())
    )
    search_input_btn.grid(row=0, column=4, padx=(15, 5), pady=8, sticky="nsew")

    add_input_btn = Button(
        input_frame,
        text="➕ Add Book",
        font=("Segoe UI", 10, "bold"),
        bg="#43aa8b",
        fg="#fff",
        activebackground="#2d6a4f",
        activeforeground="#fff",
        bd=0,
        cursor="hand2",
        width=12,
        command=lambda: insert(title_text.get(), author_text.get(), year_text.get(), isbn_text.get())
    )
    add_input_btn.grid(row=1, column=4, padx=(15, 5), pady=8, sticky="nsew")

    # List Frame
    list_frame = Frame(window, bg=BG_COLOR)
    list_frame.grid(row=2, column=0, columnspan=5, padx=15, pady=5)

    listbox = Listbox(list_frame, height=12, width=75, font=("Segoe UI", 10), bd=2, relief=GROOVE, selectbackground="#b5d0ff")
    listbox.grid(row=0, column=0, padx=(0,0), pady=5)
    listbox.bind('<<ListboxSelect>>', get_selected)

    scroll = Scrollbar(list_frame)
    scroll.grid(row=0, column=1, sticky='ns')
    listbox.config(yscrollcommand=scroll.set)
    scroll.config(command=listbox.yview)

    # Button Frame
    btn_frame = Frame(window, bg=BG_COLOR)
    btn_frame.grid(row=3, column=0, columnspan=5, pady=10)

    # Add emoji icons for clarity
    def styled_btn(text, cmd):
        return Button(
            btn_frame,
            text=text,
            width=16,
            font=("Segoe UI", 11, "bold"),
            bg=BTN_COLOR,
            fg=BTN_TEXT,
            activebackground="#3566b8",
            activeforeground=BTN_TEXT,
            bd=0,
            cursor="hand2",
            command=cmd
        )

    # Row 0: Search, Add, Update, Close
    styled_btn("🔍 Search Book", lambda: search(title_text.get(), author_text.get(), year_text.get(), isbn_text.get())).grid(row=0, column=0, padx=8, pady=5)
    styled_btn("➕ Add Book", lambda: insert(title_text.get(), author_text.get(), year_text.get(), isbn_text.get())).grid(row=0, column=1, padx=8, pady=5)
    styled_btn("✏️ Update", update).grid(row=0, column=2, padx=8, pady=5)
    styled_btn("❌ Close App", window.destroy).grid(row=0, column=3, padx=8, pady=5)

    # Row 1: View All, Delete, Clear Fields
    styled_btn("📋 View All", view).grid(row=1, column=0, padx=8, pady=5)
    styled_btn("🗑️ Delete", delete).grid(row=1, column=1, padx=8, pady=5)
    styled_btn("🧹 Clear Fields", clear_entries).grid(row=1, column=2, padx=8, pady=5)

    view()  # Show existing records on startup
    window.mainloop()


# Start with login window
if __name__ == "__main__":
    connect()  # Ensure DB and tables exist
    # Example: Add a user 'newusername' with password 'newpassword' (remove or comment after use)
    add_user('newusername', 'newpassword')
    show_login()

