# File: seeders/kategori_seeder.py
# Letakkan file ini di folder: seeders/kategori_seeder.py

from faker import Faker
import random
import sys
sys.path.append('..')
from config.database import get_connection

fake = Faker('id_ID')

kategori_fashion = [
    'Blouse wanita', 'Kemeja wanita', 'Kaos wanita', 'Dress wanita',
    'Rok wanita', 'Celana wanita', 'Jaket wanita', 'Cardigan wanita',
    'Sweater wanita', 'Blazer wanita', 'Jumpsuit wanita', 'Bodysuit wanita',
    'Tank top wanita', 'Tunik wanita', 'Gamis wanita'
]

def seed_kategori(jumlah=1000):
    """
    Generate data kategori produk sebanyak 1000 records
    AUTO_INCREMENT jadi ga perlu include id_kategori
    """
    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    
    print(f"🔄 Mulai generate {jumlah} data kategori produk...")
    
    # Skip id_kategori karena AUTO_INCREMENT
    query = "INSERT INTO kategoriproduk (nama_kategori, deskripsi) VALUES (%s, %s)"
    
    batch_size = 1000
    data_batch = []
    
    for i in range(1, jumlah + 1):
        nama_kategori = random.choice(kategori_fashion) + f" - {fake.word().capitalize()}"
        deskripsi = f"Pakaian {fake.word()} dengan berbagai model dan warna"
        
        data_batch.append((nama_kategori, deskripsi))
        
        if len(data_batch) >= batch_size or i == jumlah:
            cursor.executemany(query, data_batch)
            conn.commit()
            print(f"✅ Inserted {i}/{jumlah} kategori")
            data_batch = []
    
    cursor.close()
    conn.close()
    print(f"✅ Selesai generate {jumlah} data kategori produk")

if __name__ == "__main__":
    seed_kategori(1000)