
from faker import Faker
import random
from datetime import datetime, timedelta
import sys
sys.path.append('..')
from config.database import get_connection

fake = Faker('id_ID')

status_penerimaan = ['Menunggu', 'Diterima', 'Ditolak', 'Sebagian Diterima']
keterangan_list = [
    'Produk sesuai pesanan.',
    'Produk tidak sesuai pesanan.',
    'Supplier telat kirim.',
    'Kualitas barang bagus.',
    'Ada kerusakan sedikit.',
    'Semua barang lengkap.'
]

def seed_penerimaanbarang(jumlah=2000):

    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    
    
    query = """
    INSERT INTO penerimaanbarang 
    (tanggal_penerimaan, nomor_po, status_penerimaan, keterangan, id_supplier, id_pelanggan) 
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    
    batch_size = 1000
    data_batch = []
    
    start_date = datetime.now() - timedelta(days=365)
    
    for i in range(1, jumlah + 1):
        tanggal = fake.date_between(start_date=start_date, end_date='today')
        nomor_po = f"PO{tanggal.strftime('%Y%m%d')}{i:04d}"
        status = random.choice(status_penerimaan)
        keterangan = random.choice(keterangan_list)
        id_supplier = random.randint(1, 1000)
        id_pelanggan = random.randint(1, 3000)
        
        data_batch.append((tanggal, nomor_po, status, keterangan, id_supplier, id_pelanggan))
        
        if len(data_batch) >= batch_size or i == jumlah:
            cursor.executemany(query, data_batch)
            conn.commit()
            data_batch = []
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    seed_penerimaanbarang(2000)