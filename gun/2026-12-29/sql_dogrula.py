import sqlite3
def yeni():
    c = sqlite3.connect(":memory:")
    c.executescript("""CREATE TABLE urun(id INTEGER, ad TEXT, kategori TEXT, fiyat INTEGER);
INSERT INTO urun VALUES (1,'Lego','Oyuncak',1500),(2,'Roman','Kitap',250),(3,'Defter','Kırtasiye',100),
(4,'Puzzle','Oyuncak',600),(5,'Telefon','Elektronik',30000),(6,'Kulaklık','Elektronik',2500),(7,'Buzdolabı','Beyaz eşya',40000);""")
    return c
c = yeni()
print("urun:", c.execute("SELECT * FROM urun").fetchall())
ilk = c.execute("SELECT SUM(fiyat) FROM urun").fetchone()[0]
Y = """UPDATE urun SET fiyat = fiyat * 80 / 100
WHERE kategori <> 'Elektronik'
   OR kategori <> 'Beyaz eşya';"""
n = c.execute(Y).rowcount
son = c.execute("SELECT SUM(fiyat) FROM urun").fetchone()[0]
print("YANLIŞ güncellenen satır:", n, "verilen indirim TL:", ilk - son)
print("YANLIŞ sonrası:", c.execute("SELECT ad, fiyat FROM urun").fetchall())
c = yeni()
print("Satır satır OR:", c.execute("SELECT ad, kategori <> 'Elektronik', kategori <> 'Beyaz eşya', (kategori <> 'Elektronik' OR kategori <> 'Beyaz eşya') FROM urun").fetchall())
D = """UPDATE urun SET fiyat = fiyat * 80 / 100
WHERE kategori NOT IN
  ('Elektronik', 'Beyaz eşya');"""
n = c.execute(D).rowcount
son = c.execute("SELECT SUM(fiyat) FROM urun").fetchone()[0]
print("DOĞRU güncellenen satır:", n, "verilen indirim TL:", ilk - son)
print("DOĞRU sonrası:", c.execute("SELECT ad, fiyat FROM urun").fetchall())
c = yeni()
print("AND ile satır:", c.execute("SELECT COUNT(*) FROM urun WHERE kategori <> 'Elektronik' AND kategori <> 'Beyaz eşya'").fetchone())
print("Reels sorusu: WHERE kategori <> 'Elektronik' AND kategori <> 'Oyuncak' kaç ürün?", c.execute("SELECT COUNT(*) FROM urun WHERE kategori <> 'Elektronik' AND kategori <> 'Oyuncak'").fetchone())
print("Anket: SELECT 'Kitap' <> 'Elektronik' OR 'Kitap' <> 'Kitap'", c.execute("SELECT 'Kitap' <> 'Elektronik' OR 'Kitap' <> 'Kitap'").fetchone())
print("Anket2: SELECT 'Telefon' <> 'Telefon' OR 'Telefon' <> 'Laptop'", c.execute("SELECT 'Telefon' <> 'Telefon' OR 'Telefon' <> 'Laptop'").fetchone())
print("Günaydın mini: 'Kitap' NOT IN ('Elektronik','Kitap')", c.execute("SELECT 'Kitap' NOT IN ('Elektronik','Kitap')").fetchone())
