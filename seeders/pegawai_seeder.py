
from faker import Faker
import random
import sys
sys.path.append('..')
from config.database import get_connection

fake = Faker('id_ID')

jabatan_list = [
    'Security', 'Manager', 'Supervisor', 'Staff Gudang', 'Kasir',
    'Customer Service', 'Admin', 'Marketing', 'Sales', 'Driver'
]

def seed_pegawai(jumlah=3000):

    conn = get_connection()
    if not conn:
        return
    
    cursor = conn.cursor()
    
    
    query = "INSERT INTO pegawai (nama_pegawai, jabatan, alamat, kontak) VALUES (%s, %s, %s, %s)"
    
    batch_size = 1000
    data_batch = []
    
    for i in range(1, jumlah + 1):
        nama = fake.name()
        jabatan = random.choice(jabatan_list)
        alamat = fake.address().replace('\n', ', ')
        kontak = fake.phone_number()
        
        data_batch.append((nama, jabatan, alamat, kontak))
        
        if len(data_batch) >= batch_size or i == jumlah:
            cursor.executemany(query, data_batch)
            conn.commit()
            data_batch = []
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    seed_pegawai(3000)