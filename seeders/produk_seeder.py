from faker import Faker
import random
import sys
sys.path.append('..')
from config.database import get_connection

fake = Faker('id_ID')

produk_prefix = ['Stella', 'Vega', 'Nova', 'Luna', 'Aurora', 'Bella', 'Chloe', 'Diana']
produk_type = ['Bodysuit', 'Kemeja', 'Jumpsuit', 'Dress', 'Blouse', 'Kaos', 'Rok', 'Celana']
ukuran = ['XS', 'S', 'M', 'L', 'XL', 'XXL']
warna = ['Merah', 'Biru', 'Kuning', 'Hijau', 'Hitam', 'Putih', 'Pink', 'Abu-abu']

def seed_produk(jumlah=500000):
    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    
    # Skip id_produk karena AUTO_INCREMENT
    query = """
    INSERT INTO produk 
    (nama_produk, deskripsi_produk, harga, level_minimum, id_kategori, id_supplier) 
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    
    batch_size = 5000
    data_batch = []
    
    for i in range(1, jumlah + 1):
        nama = f"{random.choice(produk_prefix)} {random.choice(produk_type)}"
        ukuran_produk = random.choice(ukuran)
        warna_produk = random.choice(warna)
        deskripsi = f"{nama} ini didesain dengan bahan berkualitas dan nyaman digunakan.,{ukuran_produk},{warna_produk}"
        
        harga = round(random.uniform(50000, 500000), 2)
        level_minimum = random.randint(5, 50)
        id_kategori = random.randint(1, 1000)
        id_supplier = random.randint(1, 1000)
        
        data_batch.append((nama, deskripsi, harga, level_minimum, id_kategori, id_supplier))
        
        if len(data_batch) >= batch_size or i == jumlah:
            cursor.executemany(query, data_batch)
            conn.commit()
            data_batch = []
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    seed_produk(500000)