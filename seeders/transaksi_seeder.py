# File: seeders/transaksi_seeder.py
# Letakkan file ini di folder: seeders/transaksi_seeder.py
# ⚠️ TABEL BESAR: 500,000 records

from faker import Faker
import random
from datetime import datetime, timedelta
import sys
sys.path.append('..')
from config.database import get_connection

fake = Faker('id_ID')

metode_pembayaran = ['Kartu Kredit', 'Transfer Bank', 'E-Wallet', 'COD', 'Debit']

def seed_transaksi(jumlah=500000):
    """
    Generate data transaksi sebanyak 500,000 records
    AUTO_INCREMENT jadi ga perlu include id_transaksi
    TABEL BESAR - Proses akan memakan waktu!
    """
    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    
    print(f"🔄 Mulai generate {jumlah:,} data transaksi...")
    print("⏳ Ini akan memakan waktu cukup lama, mohon tunggu...")
    
    # Skip id_transaksi karena AUTO_INCREMENT
    query = """
    INSERT INTO transaksi 
    (tanggal_transaksi, total_biaya, metode_pembayaran, id_pegawai, id_pelanggan) 
    VALUES (%s, %s, %s, %s, %s)
    """
    
    batch_size = 5000
    data_batch = []
    
    start_date = datetime.now() - timedelta(days=730)
    
    for i in range(1, jumlah + 1):
        tanggal = fake.date_between(start_date=start_date, end_date='today')
        total_biaya = round(random.uniform(100000, 5000000), 2)
        metode = random.choice(metode_pembayaran)
        id_pegawai = random.randint(1, 3000)
        id_pelanggan = random.randint(1, 3000)
        
        data_batch.append((tanggal, total_biaya, metode, id_pegawai, id_pelanggan))
        
        if len(data_batch) >= batch_size or i == jumlah:
            cursor.executemany(query, data_batch)
            conn.commit()
            print(f"✅ Progress: {i:,}/{jumlah:,} transaksi ({(i/jumlah)*100:.1f}%)")
            data_batch = []
    
    cursor.close()
    conn.close()
    print(f"✅ Selesai generate {jumlah:,} data transaksi")

if __name__ == "__main__":
    seed_transaksi(500000)