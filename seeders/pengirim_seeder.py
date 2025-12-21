
from faker import Faker
import random
from datetime import datetime, timedelta
import sys
sys.path.append('..')
from config.database import get_connection

fake = Faker('id_ID')

metode_pengiriman = ['JNE', 'J&T', 'SiCepat', 'POS Indonesia', 'AnterAja', 'Ninja Express']
status_pengiriman = ['Diproses', 'Dalam Pengiriman', 'Tiba di Tujuan', 'Diterima', 'Dikembalikan']

def seed_pengirim(jumlah=3000):

    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    
    
    query = """
    INSERT INTO pengirim 
    (tanggal_kirim, metode_pengiriman, status_pengiriman, estimasi_tiba, id_transaksi) 
    VALUES (%s, %s, %s, %s, %s)
    """
    
    batch_size = 1000
    data_batch = []
    
    start_date = datetime.now() - timedelta(days=365)
    
    for i in range(1, jumlah + 1):
        tanggal_kirim = fake.date_between(start_date=start_date, end_date='today')
        metode = random.choice(metode_pengiriman)
        status = random.choice(status_pengiriman)
        
        estimasi_tiba = tanggal_kirim + timedelta(days=random.randint(2, 7))
        
        id_transaksi = random.randint(1, min(jumlah, 500000)) 
        
        data_batch.append((tanggal_kirim, metode, status, estimasi_tiba, id_transaksi))
        
        if len(data_batch) >= batch_size or i == jumlah:
            cursor.executemany(query, data_batch)
            conn.commit()
            data_batch = []
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    seed_pengirim(3000)