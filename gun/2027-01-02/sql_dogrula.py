import sqlite3
VERI = """CREATE TABLE musteri(id INTEGER, ad TEXT, telefon TEXT, sehir TEXT);
INSERT INTO musteri VALUES (1,'Ayşe','0532 111 11 11','Ankara'),(2,'Mehmet','0533 222 22 22','İstanbul'),
(3,'Can','0535 333 33 33','İzmir'),(4,'Ece','0536 444 44 44','Bursa'),(5,'Zeynep','0537 555 55 55','Antalya'),
(6,'Burak','0538 666 66 66','Konya');"""
def yeni():
    z = sqlite3.connect(":memory:"); z.executescript(VERI); return z
# 10/30 YANLIŞ
z = yeni(); eski = dict(z.execute("SELECT ad, telefon FROM musteri").fetchall())
c = z.execute("UPDATE musteri SET telefon = '0532 999 99 99';")
print("YANLIŞ UPDATE etkilenen satır:", c.rowcount)
print("Sonra:", z.execute("SELECT ad, telefon FROM musteri").fetchall())
print("Farklı telefon:", z.execute("SELECT COUNT(DISTINCT telefon) FROM musteri").fetchone()[0])
print("Kaybolan eski numara (Ayşe hariç):", sum(1 for a, t in eski.items() if a != 'Ayşe'))
# DOĞRUSU
z = yeni()
print("ÖNCE SELECT * ... WHERE id = 1:", z.execute("SELECT * FROM musteri WHERE id = 1;").fetchall())
c = z.execute("UPDATE musteri SET telefon = '0532 999 99 99' WHERE id = 1;")
print("DOĞRU UPDATE etkilenen satır:", c.rowcount, "| farklı telefon:", z.execute("SELECT COUNT(DISTINCT telefon) FROM musteri").fetchone()[0])
# Anket: WHERE id > 4
z = yeni(); c = z.execute("UPDATE musteri SET sehir = 'İzmir' WHERE id > 4;")
print("Anket UPDATE ... WHERE id > 4 etkilenen:", c.rowcount)
# Günaydın mini soru: WHERE'siz UPDATE kaç satır? (tablo 6)
z = yeni(); print("Günaydın: WHERE'siz UPDATE / toplam:", z.execute("UPDATE musteri SET sehir='X'").rowcount, z.execute("SELECT COUNT(*) FROM musteri").fetchone()[0])
# 11/30 ön kontrol (3 Ocak): sütun listesiz INSERT
k = sqlite3.connect(":memory:")
k.execute("CREATE TABLE urun(ad TEXT, stok INTEGER, fiyat INTEGER)")
k.execute("INSERT INTO urun VALUES ('Kalem', 40, 12);")  # niyet: fiyat 40, stok 12
print("11/30 ön: sütunsuz INSERT →", k.execute("SELECT ad, stok, fiyat FROM urun").fetchall())
k.execute("DELETE FROM urun"); k.execute("INSERT INTO urun (ad, fiyat, stok) VALUES ('Kalem', 40, 12);")
print("11/30 ön: sütun listeli →", k.execute("SELECT ad, stok, fiyat FROM urun").fetchall())
