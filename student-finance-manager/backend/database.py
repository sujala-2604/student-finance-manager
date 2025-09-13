import sqlite3
DB_PATH = "expenses.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS expenses
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, amount REAL, description TEXT, category TEXT)''')
    conn.commit()
    conn.close()

def add_expense_record(rec):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO expenses (amount, description, category) VALUES (?, ?, ?)",
              (rec['amount'], rec['description'], rec['category']))
    conn.commit()
    conn.close()

def get_expenses():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT amount, description, category FROM expenses ORDER BY id DESC")
    rows = c.fetchall()
    conn.close()
    return [{"amount": r[0], "description": r[1], "category": r[2]} for r in rows]
