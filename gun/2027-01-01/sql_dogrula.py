import sqlite3
z = sqlite3.connect(":memory:")
z.executescript("""CREATE TABLE siparis(id INTEGER, tutar INTEGER, kargo INTEGER);
INSERT INTO siparis VALUES (1,400,50),(2,900,NULL),(3,300,50),(4,1200,NULL),(5,650,50);""")
print("SUM(tutar):", z.execute("SELECT SUM(tutar) FROM siparis").fetchone())
print("YANLIŞ SUM(tutar + kargo):", z.execute("SELECT SUM(tutar + kargo) FROM siparis").fetchone())
print("Satır satır tutar + kargo:", z.execute("SELECT id, tutar, kargo, tutar + kargo FROM siparis").fetchall())
print("DOĞRU SUM(tutar + COALESCE(kargo, 0)):", z.execute("SELECT SUM(tutar + COALESCE(kargo, 0)) FROM siparis").fetchone())
print("Reels sorusu SELECT 900 + NULL:", z.execute("SELECT 900 + NULL").fetchone())
print("Anket COUNT(kargo) / COUNT(*):", z.execute("SELECT COUNT(kargo), COUNT(*) FROM siparis").fetchone())
print("Günaydın: COALESCE(NULL, 0):", z.execute("SELECT COALESCE(NULL, 0)").fetchone())
# 10/30 ön kontrol (2 Ocak): WHERE'siz UPDATE
k = sqlite3.connect(":memory:")
k.executescript("""CREATE TABLE musteri(id INTEGER, ad TEXT, telefon TEXT);
INSERT INTO musteri VALUES (1,'Ayşe','0532 111 11 11'),(2,'Mehmet','0533 222 22 22'),(3,'Can','0535 333 33 33'),
(4,'Ece','0536 444 44 44'),(5,'Zeynep','0537 555 55 55'),(6,'Burak','0538 666 66 66');""")
cur = k.execute("UPDATE musteri SET telefon = '0532 999 99 99';")
print("10/30 ön: WHERE'siz UPDATE etkilenen:", cur.rowcount, "| farklı telefon:", k.execute("SELECT COUNT(DISTINCT telefon) FROM musteri").fetchone())
