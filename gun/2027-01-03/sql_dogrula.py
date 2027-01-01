import sqlite3
VERI = """CREATE TABLE urun(ad TEXT, stok INTEGER, fiyat INTEGER);
INSERT INTO urun (ad, stok, fiyat) VALUES ('Defter', 25, 60), ('Silgi', 80, 15), ('Cetvel', 30, 35);"""
def yeni():
    z = sqlite3.connect(":memory:"); z.executescript(VERI); return z
# 11/30 YANLIŞ: niyet fiyat 40, stok 12
z = yeni(); z.execute("INSERT INTO urun VALUES ('Kalem', 40, 12);")
print("YANLIŞ sütunsuz INSERT → Kalem:", z.execute("SELECT ad, stok, fiyat FROM urun WHERE ad='Kalem'").fetchall())
print("Sütun sırası:", [r[1] for r in z.execute("PRAGMA table_info(urun)")])
print("Kasa: 3 kalem =", z.execute("SELECT 3 * fiyat FROM urun WHERE ad='Kalem'").fetchone()[0], "TL")
print("Tablo:", z.execute("SELECT * FROM urun").fetchall())
# DOĞRUSU
z = yeni(); z.execute("INSERT INTO urun (ad, fiyat, stok) VALUES ('Kalem', 40, 12);")
print("DOĞRU sütun listeli → Kalem:", z.execute("SELECT ad, stok, fiyat FROM urun WHERE ad='Kalem'").fetchall())
# Anket: stok verilmezse
z = yeni(); z.execute("INSERT INTO urun (ad, fiyat) VALUES ('Makas', 15);")
print("Anket stok:", z.execute("SELECT stok, stok IS NULL FROM urun WHERE ad='Makas'").fetchall())
# 12/30 ön kontrol (4 Ocak): WHERE ad ile UPDATE
k = sqlite3.connect(":memory:")
k.executescript("""CREATE TABLE musteri(id INTEGER, ad TEXT, sehir TEXT, aktif INTEGER);
INSERT INTO musteri VALUES (1,'Ayşe','Ankara',1),(2,'Mehmet','İzmir',1),(3,'Ayşe','İstanbul',1),(4,'Can','Bursa',1),(5,'Ayşe','İzmir',1),(6,'Ece','Antalya',1);""")
c = k.execute("UPDATE musteri SET aktif = 0 WHERE ad = 'Ayşe';")
print("12/30 ön: WHERE ad = 'Ayşe' etkilenen:", c.rowcount)
