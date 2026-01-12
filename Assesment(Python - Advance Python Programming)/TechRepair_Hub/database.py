import sqlite3

DB_NAME = "repairmate.db"

def connect():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS repairs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        device_model TEXT,
        issue TEXT,
        status TEXT,
        technician TEXT
    )
    """)

    conn.commit()
    conn.close()

def add_customer(name, phone):
    conn = connect()
    cur = conn.cursor()
    cur.execute("INSERT INTO customers (name, phone) VALUES (?, ?)", (name, phone))
    conn.commit()
    conn.close()


def add_repair(customer_id, device_model, issue, status, technician):
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO repairs (customer_id, device_model, issue, status, technician)
        VALUES (?, ?, ?, ?, ?)
    """, (customer_id, device_model, issue, status, technician))
    conn.commit()
    conn.close()


def get_all_repairs():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT device_model, status FROM repairs")
    rows = cur.fetchall()
    conn.close()
    return rows

def update_customer(customer_id, new_phone):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "UPDATE customers SET phone=? WHERE id=?",
        (new_phone, customer_id)
    )
    conn.commit()
    conn.close()

def get_customers():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM customers")
    rows = cur.fetchall()
    conn.close()
    return rows

def debug_show_all():
    conn = connect()
    cur = conn.cursor()

    print("\n--- CUSTOMERS ---")
    cur.execute("SELECT * FROM customers")
    for row in cur.fetchall():
        print(row)

    print("\n--- REPAIRS ---")
    cur.execute("SELECT * FROM repairs")
    for row in cur.fetchall():
        print(row)

    conn.close()

def update_repair_status(repair_id, new_status):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "UPDATE repairs SET status=? WHERE id=?",
        (new_status, repair_id)
    )

    conn.commit()
    conn.close()

def get_repairs():
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT id, device_model, status FROM repairs")
    rows = cur.fetchall()

    conn.close()
    return rows
