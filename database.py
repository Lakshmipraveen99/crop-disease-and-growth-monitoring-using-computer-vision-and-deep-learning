import sqlite3

connection = sqlite3.connect("crop_database.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS disease_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    vegetable TEXT,
    disease TEXT,
    confidence REAL,
    image_path TEXT,
    scan_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS growth_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    vegetable TEXT,
    growth_percentage REAL,
    observation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

connection.commit()


def save_disease(vegetable, disease, confidence, image_path):
    cursor.execute("""
    INSERT INTO disease_records
    (vegetable, disease, confidence, image_path)
    VALUES (?, ?, ?, ?)
    """, (vegetable, disease, confidence, image_path))

    connection.commit()
    print("Disease Record Saved")


def save_growth(vegetable, percentage):
    cursor.execute("""
    INSERT INTO growth_records
    (vegetable, growth_percentage)
    VALUES (?, ?)
    """, (vegetable, percentage))

    connection.commit()
    print("Growth Record Saved")


def display_records():
    cursor.execute("SELECT * FROM disease_records")
    records = cursor.fetchall()

    for record in records:
        print(record)


def close_database():
    connection.close()