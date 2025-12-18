# File: seeders/detail_transaksi_seeder.py
# Letakkan file ini di folder: seeders/detail_transaksi_seeder.py

from faker import Faker
import random
import sys
sys.path.append('..')
from config.database import get_connection

fake = Faker('id_ID')

def seed_detail_transaksi(jumlah_transaksi=3000, avg_items_per_transaksi=3):
    """
    Generate data detail transaksi
    Setiap transaksi memiliki 1-5 item produk (rata-rata 3)
    TIDAK perlu id karena menggunakan Composite Primary Key (id_transaksi, id_produk)
    """
    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    
    print(f"🔄 Mulai generate detail transaksi...")
    
    # Ambil data yang diperlukan
    cursor.execute("SELECT COUNT(*) FROM transaksi")
    total_transaksi = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM produk")
    total_produk = cursor.fetchone()[0]
    
    if total_transaksi == 0:
        print("❌ Error: Tidak ada data transaksi. Jalankan transaksi_seeder terlebih dahulu!")
        cursor.close()
        conn.close()
        return
    
    if total_produk == 0:
        print("❌ Error: Tidak ada data produk. Jalankan produk_seeder terlebih dahulu!")
        cursor.close()
        conn.close()
        return
    
    # Ambil semua harga produk
    cursor.execute("SELECT id_produk, harga FROM produk")
    produk_harga = {row[0]: row[1] for row in cursor.fetchall()}
    
    # Query untuk insert detail_transaksi
    # Composite PK: (id_transaksi, id_produk) - tidak perlu AUTO_INCREMENT
    query = """
    INSERT INTO detail_transaksi 
    (id_transaksi, id_produk, jumlah, harga_satuan, subtotal) 
    VALUES (%s, %s, %s, %s, %s)
    """
    
    batch_size = 1000
    data_batch = []
    total_records = 0
    
    # Loop untuk setiap transaksi
    for id_transaksi in range(1, min(jumlah_transaksi, total_transaksi) + 1):
        # Setiap transaksi punya 1-5 item (rata-rata 3)
        num_items = random.randint(1, 5)
        
        # Pilih produk random tanpa duplikasi untuk transaksi ini
        selected_products = random.sample(list(produk_harga.keys()), min(num_items, len(produk_harga)))
        
        for id_produk in selected_products:
            jumlah = random.randint(1, 10)  # Jumlah item dibeli
            harga_satuan = produk_harga[id_produk]
            subtotal = jumlah * harga_satuan
            
            data_batch.append((id_transaksi, id_produk, jumlah, harga_satuan, subtotal))
            total_records += 1
            
            # Insert batch
            if len(data_batch) >= batch_size:
                try:
                    cursor.executemany(query, data_batch)
                    conn.commit()
                    print(f"✅ Inserted {total_records} detail transaksi (Transaksi: {id_transaksi}/{jumlah_transaksi})")
                    data_batch = []
                except Exception as e:
                    print(f"❌ Error inserting batch: {e}")
                    conn.rollback()
                    break
    
    # Insert sisa data
    if data_batch:
        try:
            cursor.executemany(query, data_batch)
            conn.commit()
            print(f"✅ Inserted {total_records} detail transaksi (Final)")
        except Exception as e:
            print(f"❌ Error inserting final batch: {e}")
            conn.rollback()
    
    cursor.close()
    conn.close()
    print(f"✅ Selesai generate {total_records} detail transaksi dari {min(jumlah_transaksi, total_transaksi)} transaksi")

if __name__ == "__main__":
    seed_detail_transaksi(3000, 3)