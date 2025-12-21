from faker import Faker
import sys
sys.path.append('..')
from config.database import get_connection

fake = Faker('id_ID')

def seed_supplier(jumlah=1000):
   
    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
        
    query = "INSERT INTO supplier (nama_supplier, kontak_supplier) VALUES (%s, %s)"
    
    batch_size = 1000
    data_batch = []
    
    for i in range(1, jumlah + 1):
        nama = fake.name()
        kontak = fake.phone_number()
        
        data_batch.append((nama, kontak))
        
        if len(data_batch) >= batch_size or i == jumlah:
            cursor.executemany(query, data_batch)
            conn.commit()
            data_batch = []
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    seed_supplier(1000)