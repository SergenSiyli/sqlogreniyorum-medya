import sqlite3
VERI = """CREATE TABLE musteri(id INTEGER PRIMARY KEY, ad TEXT, sehir TEXT, aktif INTEGER);
INSERT INTO musteri VALUES (1,'Ayşe','Ankara',1),(2,'Mehmet','İzmir',1),(3,'Ayşe','İstanbul',1),(4,'Can','Bursa',1),(5,'Ayşe','İzmir',1),(6,'Ece','Antalya',1);"""
def yeni():
    z = sqlite3.connect(":memory:"); z.executescript(VERI); return z
# 12/30 YANLIŞ: Ankara'daki Ayşe (id 1) kapanacaktı
z = yeni(); c = z.execute("UPDATE musteri SET aktif = 0 WHERE ad = 'Ayşe';")
print("YANLIŞ WHERE ad = 'Ayşe' → değişen satır:", c.rowcount)
print("Tablo:", z.execute("SELECT * FROM musteri").fetchall())
print("Aktif kalan:", z.execute("SELECT COUNT(*) FROM musteri WHERE aktif = 1").fetchone()[0])
# DOĞRUSU 1: önce SELECT
z = yeni()
print("SELECT id, sehir … WHERE ad = 'Ayşe':", z.execute("SELECT id, sehir FROM musteri WHERE ad = 'Ayşe';").fetchall())
c = z.execute("UPDATE musteri SET aktif = 0 WHERE id = 1;")
print("DOĞRU WHERE id = 1 → değişen satır:", c.rowcount, z.execute("SELECT * FROM musteri WHERE aktif = 0").fetchall())
# Anket: olmayan id
z = yeni(); c = z.execute("UPDATE musteri SET aktif = 0 WHERE id = 7;")
print("Anket WHERE id = 7 → hata yok, değişen:", c.rowcount)
# Günaydın mini soru: PRIMARY KEY tekrarı reddedilir
z = yeni()
try:
    z.execute("INSERT INTO musteri VALUES (1,'Zeynep','Bursa',1)"); print("PK tekrar kabul")
except sqlite3.IntegrityError as e: print("PK tekrar reddedildi:", e)
# 13/30 ön kontrol (5 Ocak): stok = 10 yerine stok - 10
k = sqlite3.connect(":memory:")
k.executescript("CREATE TABLE urun(id INTEGER PRIMARY KEY, ad TEXT, stok INTEGER); INSERT INTO urun VALUES (1,'Defter',60),(2,'Kalem',45),(3,'Silgi',80);")
k.execute("UPDATE urun SET stok = 10 WHERE id = 1;")
print("13/30 ön YANLIŞ stok = 10 → Defter stok:", k.execute("SELECT stok FROM urun WHERE id=1").fetchone()[0])
k.execute("UPDATE urun SET stok = 60 WHERE id = 1;"); k.execute("UPDATE urun SET stok = stok - 10 WHERE id = 1;")
print("13/30 ön DOĞRU stok = stok - 10 → Defter stok:", k.execute("SELECT stok FROM urun WHERE id=1").fetchone()[0])
