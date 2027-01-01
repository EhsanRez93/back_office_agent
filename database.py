import sqlite3
from datetime import datetime
DB_FILE = "shop.db"

def create_database():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("DROP TABLE IF EXISTS orders")
    conn.execute("""
        CREATE TABLE orders (
            order_id INTEGER PRIMARY KEY,
            customer TEXT,
            product TEXT,
            price REAL,
            days_since_delivery INTEGER
        )
    """)
    conn.execute("CREATE TABLE IF NOT EXISTS decisions (time TEXT, order_id INTEGER, status TEXT, decision TEXT)")
    orders = [
        (1041, "Anaa", "Headphones", 60.0, 20),
        (1042, "Peter", "Coffee Mug", 45.0, 3),
        (1043, "John", "Laptop", 1200.0, 15),
        (1044, "Mary", "Smartphone", 800.0, 7),
        (1045, "David", "Tablet", 400.0, 12),
        (1046, "Sarah", "Camera", 500.0, 5),
        (1047, "Michael", "Smartwatch", 250.0, 10),
        (1048, "Emily", "Bluetooth Speaker", 80.0, 2),
        (1049, "Daniel", "Gaming Console", 300.0, 18),
        (1050, "Olivia", "Wireless Earbuds", 150.0, 1),
        (1051, "Peter", "USB", 58.0, 6)
    ]
    conn.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", orders)
    conn.commit()
    conn.close()

def find_order(order_id):
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    row = conn.execute(
        "SELECT * FROM orders WHERE order_id = ?", (order_id,)
    ).fetchone()
    conn.close()

    if row is None:
        return None
    return dict(row)

def find_orders_by_customer(name):
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT * FROM orders WHERE LOWER(customer) = LOWER(?)", (name,)
    ).fetchall()
    conn.close()

    return [dict(row) for row in rows]

def save_decision(order_id, status, decision):
    conn = sqlite3.connect(DB_FILE)
    now = datetime.now().isoformat(timespec="seconds")
    conn.execute("INSERT INTO decisions VALUES (?, ?, ?, ?)", (now, order_id, status, decision))
    conn.commit()
    conn.close()

def delete_decisions():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("DELETE FROM decisions")
    conn.commit()
    conn.close()
    
def show_decisions():
    conn = sqlite3.connect(DB_FILE)
    for row in conn.execute("SELECT * FROM decisions"):
        print(row)
    conn.close()

def already_refunded(order_id):
    conn = sqlite3.connect(DB_FILE)
    row = conn.execute(
        "SELECT * FROM decisions WHERE order_id = ? AND status = 'approved'",
        (order_id,),  
    ).fetchone()
    conn.close()
    return row is not None

if __name__ == "__main__":
    create_database()
    print(find_order(1042))
    print(find_order(9999))
    print(find_orders_by_customer("PETER"))
    print(find_orders_by_customer("Nobody"))