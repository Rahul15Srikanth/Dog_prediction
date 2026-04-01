import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'system.db')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS owners (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        gender TEXT,
        address TEXT,
        map_link TEXT
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS dogs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        breed_name TEXT,
        image_path TEXT,
        vaccine_status TEXT
    )
    ''')
    
    conn.commit()
    conn.close()

def insert_owner(name, gender, address, map_link):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO owners (name, gender, address, map_link) VALUES (?, ?, ?, ?)",
        (name, gender, address, map_link)
    )
    conn.commit()
    owner_id = cursor.lastrowid
    conn.close()
    return owner_id

def insert_dog(breed_name, image_path, vaccine_status):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO dogs (breed_name, image_path, vaccine_status) VALUES (?, ?, ?)",
        (breed_name, image_path, vaccine_status)
    )
    conn.commit()
    dog_id = cursor.lastrowid
    conn.close()
    return dog_id
