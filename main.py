
import time
from seeders.supplier_seeder import seed_supplier
from seeders.kategori_seeder import seed_kategori
from seeders.pegawai_seeder import seed_pegawai
from seeders.pelanggan_seeder import seed_pelanggan
from seeders.produk_seeder import seed_produk
from seeders.transaksi_seeder import seed_transaksi
from seeders.stok_seeder import seed_stok
from seeders.penerimaanbarang_seeder import seed_penerimaanbarang
from seeders.pengirim_seeder import seed_pengirim
from seeders.detail_transaksi_seeder import seed_detail_transaksi
from seeders.detailpenerimaan_seeder import seed_detailpenerimaan

def run_all_seeders():

    start_time = time.time()
    
    # 1. Seed Supplier (1,000 data)
    seed_supplier(1000)
    
    # 2. Seed Kategori (1,000 data)
    seed_kategori(1000)
    
    # 3. Seed Pegawai (3,000 data)
    seed_pegawai(3000)
    
    # 4. Seed Pelanggan (3,000 data)
    seed_pelanggan(3000)
    
    # 5. Seed Produk (500,000 data) - TABEL BESAR 1
    seed_produk(500000)
    
    # 6. Seed Transaksi (500,000 data) - TABEL BESAR 2
    seed_transaksi(500000)
    
    # 7. Seed Stok (3,000 data)
    seed_stok(3000)
    
    # 8. Seed Penerimaan Barang (2,000 data)
    seed_penerimaanbarang(2000)
    
    # 9. Seed Pengirim (3,000 data)
    seed_pengirim(3000)
    
    # 10. Seed Detail Transaksi (~9,000 data)
    seed_detail_transaksi(3000, 3)  # 3000 transaksi, rata-rata 3 item
    
    # 11. Seed Detail Penerimaan (~8,000 data)
    seed_detailpenerimaan(2000, 4)  # 2000 penerimaan, rata-rata 4 item
    
    # Selesai
    end_time = time.time()
    duration = end_time - start_time
    
    print(f"   1. Supplier: 1,000")
    print(f"   2. Kategori: 1,000")
    print(f"   3. Pegawai: 3,000")
    print(f"   4. Pelanggan: 3,000")
    print(f"   5. Produk: 500,000")
    print(f"   6. Transaksi: 500,000")
    print(f"   7. Stok: 3,000")
    print(f"   8. Penerimaan Barang: 2,000")
    print(f"   9. Pengiriman: 3,000")
    print(f"   10. Detail Transaksi: ~9,000")
    print(f"   11. Detail Penerimaan: ~8,000")
    print(f"   TOTAL: ~1,025,000 records")

if __name__ == "__main__":
    run_all_seeders()
    