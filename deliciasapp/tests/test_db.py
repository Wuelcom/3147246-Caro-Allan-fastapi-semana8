import sqlite3


def test_insert_cliente():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE clientes (id INTEGER PRIMARY KEY, nombre TEXT, correo TEXT)"
    )
    cursor.execute(
        "INSERT INTO clientes (nombre, correo) VALUES ('Ana', 'ana@test.com')"
    )
    cursor.execute("SELECT * FROM clientes WHERE nombre='Ana'")
    result = cursor.fetchone()
    assert result[1] == "Ana"
