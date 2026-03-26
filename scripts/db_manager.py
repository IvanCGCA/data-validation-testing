import sqlite3

def create_test_db():
    conn = sqlite3.connect('data/database.db')
    cursor = conn.cursor()
    
    # Crear tabla de transacciones
    cursor.execute('DROP TABLE IF EXISTS transactions')
    cursor.execute('''
        CREATE TABLE transactions (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            amount REAL,
            status TEXT
        )
    ''')
    
    # Insertar datos (algunos con errores a propósito)
    data = [
        (1, 101, 500.0, 'completed'),
        (2, 102, -20.0, 'completed'),   # ERROR: Monto negativo
        (3, 101, 500.0, 'completed'),   # ERROR: Duplicado
        (4, 999, 100.0, 'completed'),   # ERROR: Usuario inválido
    ]
    
    cursor.executemany('INSERT INTO transactions VALUES (?,?,?,?)', data)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_test_db()