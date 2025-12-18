from config.database import get_connection

def seed_users():
    conn = get_connection()
    cursor = conn.cursor()

    users = [
        ("Adi", "adi@gmail.com"),
        ("Budi", "budi@gmail.com"),
        ("Citra", "citra@gmail.com")
    ]

    query = "INSERT INTO users (name, email) VALUES (%s, %s)"
    cursor.executemany(query, users)

    conn.commit()
    cursor.close()
    conn.close()

    print("Seeder users berhasil")
