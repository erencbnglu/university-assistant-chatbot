import sqlite3



# Veritabanına bağlan
conn = sqlite3.connect('takvim.db')
cursor = conn.cursor()

# Tabloyu oluştur (eğer yoksa)
cursor.execute('''
CREATE TABLE IF NOT EXISTS takvim (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    donem TEXT,
    etkinlik TEXT,
    baslangic_tarihi TEXT,
    bitis_tarihi TEXT
)
''')


# Güz dönemi verileri
güz_etkinlikler = [
    ("Güz", "Ders Kayıtları", "2024-09-23", "2024-09-29"),
    ("Güz", "Ders Başlangıcı", "2024-09-30", "2024-09-30"),
    ("Güz", "Kayıt Dondurma Son Günü", "2024-11-15", "2024-11-15"),
    ("Güz", "Ara Sınavlar", "2024-11-16", "2024-11-24"),
    ("Güz", "Yarıyıl Sonu Sınavları", "2025-01-11", "2025-01-23"),

]

# Bahar dönemi verileri
bahar_etkinlikler = [

    ("Bahar", "Ders Kayıtları", "2025-02-03", "2025-02-09"),
    ("Bahar", "Derslerin Başlaması", "2025-02-10", "2025-02-10"),
    ("Bahar", "Kayıt Dondurma Son Günü", "2025-03-18", "2025-03-18"),
    ("Bahar", "Ara Sınavlar", "2025-03-19", "2025-03-28"),
    ("Bahar", "Yarıyıl Sonu Sınavları", "2025-06-10", "2025-06-23"),
]

# Verileri birleştir
etkinlikler = güz_etkinlikler + bahar_etkinlikler

# Veritabanına ekle
cursor.executemany('''
    INSERT INTO takvim (donem, etkinlik, baslangic_tarihi, bitis_tarihi)
    VALUES (?, ?, ?, ?)
''', etkinlikler)

conn.commit()
conn.close()

print("✅ Güz ve Bahar dönemi etkinlikleri başarıyla eklendi.")