import sqlite3

DATABASE = "database.db"

def init_db(reset: bool = True):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    if reset:
        cursor.execute("DROP TABLE IF EXISTS accounts")
        cursor.execute("DROP TABLE IF EXISTS users")

    # Tabla users
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        role TEXT NOT NULL
    )
    """)

    # Tabla accounts
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS accounts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        account TEXT NOT NULL UNIQUE,
        balance REAL NOT NULL DEFAULT 0,
        user_id INTEGER,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)

    # Datos de prueba (usuarios)
    cursor.execute("INSERT OR IGNORE INTO users (username, password, role) VALUES (?, ?, ?)",
                   ("admin", "admin123", "admin"))
    cursor.execute("INSERT OR IGNORE INTO users (username, password, role) VALUES (?, ?, ?)",
                   ("user1", "pass123", "user"))
    cursor.execute("INSERT OR IGNORE INTO users (username, password, role) VALUES (?, ?, ?)",
                   ("user2", "pass123", "user"))

    # Obtener IDs para asociar cuentas
    cursor.execute("SELECT id FROM users WHERE username='user1'")
    user1_id = cursor.fetchone()[0]
    cursor.execute("SELECT id FROM users WHERE username='user2'")
    user2_id = cursor.fetchone()[0]

    # Datos de prueba (cuentas)
    cursor.execute("INSERT OR IGNORE INTO accounts (account, balance, user_id) VALUES (?, ?, ?)",
                   ("A1", 500.00, user1_id))
    cursor.execute("INSERT OR IGNORE INTO accounts (account, balance, user_id) VALUES (?, ?, ?)",
                   ("A2", 250.00, user2_id))

    conn.commit()
    conn.close()
    print("✅ Base de datos creada/actualizada: database.db")

if __name__ == "__main__":
    init_db(reset=True)  # reset=True borra y recrea todo (ideal para pruebas)