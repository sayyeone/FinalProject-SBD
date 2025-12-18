# File: seeders/stok_seeder.py
# Letakkan file ini di folder: seeders/stok_seeder.py

from faker import Faker
import random
import sys
sys.path.append('..')
from config.database import get_connection

fake = Faker('id_ID')

lokasi_gudang = [
    'Gudang Jakarta', 'Gudang Surabaya', 'Gudang Bandung',
    'Gudang Semarang', 'Gudang Medan', 'Gudang Makassar',
    'Gudang Pontianak', 'Gudang Balikpapan', 'Gudang Palembang'
]

def seed_stok(jumlah=3000):
    """
    Generate data stok sebanyak 3000 records
    id_produk adalah FK dari tabel produk (1 stok per produk)
    """
    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    
    print(f"🔄 Mulai generate {jumlah} data stok...")
    
    query = "INSERT INTO stok (id_produk, jumlah, lokasi) VALUES (%s, %s, %s)"
    
    batch_size = 1000
    data_batch = []
    
    for i in range(1, jumlah + 1):
        id_produk = i  # Asumsi ada 3000 produk pertama yang di-stock
        jumlah_stok = random.randint(10, 500)
        lokasi = random.choice(lokasi_gudang)
        
        data_batch.append((id_produk, jumlah_stok, lokasi))
        
        if len(data_batch) >= batch_size or i == jumlah:
            cursor.executemany(query, data_batch)
            conn.commit()
            print(f"✅ Inserted {i}/{jumlah} stok")
            data_batch = []
    
    cursor.close()
    conn.close()
    print(f"✅ Selesai generate {jumlah} data stok")

if __name__ == "__main__":
    seed_stok(3000)