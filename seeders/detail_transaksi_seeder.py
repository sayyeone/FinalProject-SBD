

from faker import Faker
import random
import sys
sys.path.append('..')
from config.database import get_connection

fake = Faker('id_ID')

def seed_detail_transaksi(jumlah_transaksi=3000, avg_items_per_transaksi=3):

    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    
    
    cursor.execute("SELECT COUNT(*) FROM transaksi")
    total_transaksi = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM produk")
    total_produk = cursor.fetchone()[0]
    
    if total_transaksi == 0:
        cursor.close()
        conn.close()
        return
    
    if total_produk == 0:
        cursor.close()
        conn.close()
        return
    
    cursor.execute("SELECT id_produk, harga FROM produk")
    produk_harga = {row[0]: row[1] for row in cursor.fetchall()}
    

    query = """
    INSERT INTO detail_transaksi 
    (id_transaksi, id_produk, jumlah, harga_satuan, subtotal) 
    VALUES (%s, %s, %s, %s, %s)
    """
    
    batch_size = 1000
    data_batch = []
    total_records = 0
    
    for id_transaksi in range(1, min(jumlah_transaksi, total_transaksi) + 1):
        num_items = random.randint(1, 5)
        
        selected_products = random.sample(list(produk_harga.keys()), min(num_items, len(produk_harga)))
        
        for id_produk in selected_products:
            jumlah = random.randint(1, 10)
            harga_satuan = produk_harga[id_produk]
            subtotal = jumlah * harga_satuan
            
            data_batch.append((id_transaksi, id_produk, jumlah, harga_satuan, subtotal))
            total_records += 1
            
            # Insert batch
            if len(data_batch) >= batch_size:
                try:
                    cursor.executemany(query, data_batch)
                    conn.commit()
                    data_batch = []
                except Exception as e:
                    conn.rollback()
                    break
    
    if data_batch:
        try:
            cursor.executemany(query, data_batch)
            conn.commit()
        except Exception as e:

            conn.rollback()
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    seed_detail_transaksi(3000, 3)