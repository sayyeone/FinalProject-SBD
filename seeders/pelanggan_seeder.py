# File: seeders/pelanggan_seeder.py
# Letakkan file ini di folder: seeders/pelanggan_seeder.py

from faker import Faker
import sys
sys.path.append('..')
from config.database import get_connection

fake = Faker('id_ID')

def seed_pelanggan(jumlah=3000):
    """
    Generate data pelanggan sebanyak 3000 records
    AUTO_INCREMENT jadi ga perlu include id_pelanggan
    Struktur: nama, alamat, kontak
    """
    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    
    print(f"🔄 Mulai generate {jumlah} data pelanggan...")
    
    # Skip id_pelanggan karena AUTO_INCREMENT
    query = "INSERT INTO pelanggan (nama, alamat, kontak) VALUES (%s, %s, %s)"
    
    batch_size = 1000
    data_batch = []
    
    for i in range(1, jumlah + 1):
        nama = fake.name()
        alamat = fake.address().replace('\n', ', ')
        kontak = fake.phone_number()
        
        data_batch.append((nama, alamat, kontak))
        
        if len(data_batch) >= batch_size or i == jumlah:
            cursor.executemany(query, data_batch)
            conn.commit()
            print(f"✅ Inserted {i}/{jumlah} pelanggan")
            data_batch = []
    
    cursor.close()
    conn.close()
    print(f"✅ Selesai generate {jumlah} data pelanggan")

if __name__ == "__main__":
    seed_pelanggan(3000)