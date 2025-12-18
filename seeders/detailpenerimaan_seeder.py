# File: seeders/detailpenerimaan_seeder.py
# Letakkan file ini di folder: seeders/detailpenerimaan_seeder.py

from faker import Faker
import random
import sys
sys.path.append('..')
from config.database import get_connection

fake = Faker('id_ID')

def seed_detailpenerimaan(jumlah_penerimaan=2000, rata_item_per_penerimaan=4):
    """
    Generate detail penerimaan barang
    Setiap penerimaan punya 2-6 item produk
    Composite Primary Key: (id_penerimaan, id_produk)
    """
    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    
    total_detail = jumlah_penerimaan * rata_item_per_penerimaan
    print(f"🔄 Mulai generate ~{total_detail:,} detail penerimaan...")
    
    query = """
    INSERT INTO detailpenerimaan 
    (id_penerimaan, id_produk, jumlah_terima) 
    VALUES (%s, %s, %s)
    """
    
    batch_size = 1000
    data_batch = []
    count = 0
    
    for id_penerimaan in range(1, jumlah_penerimaan + 1):
        # Setiap penerimaan punya 2-6 item
        jumlah_item = random.randint(2, 6)
        produk_dipilih = random.sample(range(1, 500001), jumlah_item)
        
        for id_produk in produk_dipilih:
            jumlah_terima = random.randint(10, 500)
            
            data_batch.append((id_penerimaan, id_produk, jumlah_terima))
            count += 1
            
            if len(data_batch) >= batch_size:
                cursor.executemany(query, data_batch)
                conn.commit()
                print(f"✅ Inserted {count:,} detail penerimaan")
                data_batch = []
    
    # Insert sisa data
    if data_batch:
        cursor.executemany(query, data_batch)
        conn.commit()
        print(f"✅ Inserted {count:,} detail penerimaan")
    
    cursor.close()
    conn.close()
    print(f"✅ Selesai generate {count:,} detail penerimaan")

if __name__ == "__main__":
    seed_detailpenerimaan(2000, 4)