# File: config/database.py
# Letakkan file ini di folder: config/database.py

import mysql.connector
from mysql.connector import Error

def get_connection():
    """
    Membuat koneksi ke database MySQL
    Returns: connection object atau None jika gagal
    """
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='db_tokobj',
            user='root',
            password=''  # Kosongkan kalau ga ada password
        )
        
        if connection.is_connected():
            print("✅ Berhasil terhubung ke database MySQL")
            return connection
            
    except Error as e:
        print(f"❌ Error saat koneksi ke database: {e}")
        return None

def close_connection(connection):
    """
    Menutup koneksi database
    """
    if connection and connection.is_connected():
        connection.close()
        print("✅ Koneksi database ditutup")