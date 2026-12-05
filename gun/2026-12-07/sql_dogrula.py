import sqlite3
c = sqlite3.connect(':memory:')
# Reels 7 Aralık 18:00: Gün 14/30 MIN / MAX — WHERE puan = MAX(puan) → hata; doğrusu alt sorgu
c.executescript('''create table sinav(ad text, puan int);
insert into sinav values ('Ayşe',85),('Can',92),('Ece',78),('Deniz',64);''')
print('tablo:', c.execute('select * from sinav').fetchall())
try:
    print("EKRAN YANLIS:", c.execute("SELECT ad FROM sinav\nWHERE puan = MAX(puan);").fetchall())
except Exception as e:
    print("EKRAN YANLIS: HATA ->", type(e).__name__, e)
print("EKRAN DOGRU:", c.execute("SELECT ad FROM sinav\nWHERE puan =\n (SELECT MAX(puan) FROM sinav);").fetchall())
print("YORUM en dusuk puan:", c.execute("SELECT ad FROM sinav WHERE puan = (SELECT MIN(puan) FROM sinav);").fetchall())
print("GUNAYDIN MAX(fiyat) 30,120,75:", c.execute("SELECT MAX(x) FROM (SELECT 30 x UNION ALL SELECT 120 UNION ALL SELECT 75)").fetchall())
print("ANKET MAX metin '9','10':", c.execute("SELECT MAX(x) FROM (SELECT '9' x UNION ALL SELECT '10')").fetchall())
print("ANKET MAX sayi 9,10:", c.execute("SELECT MAX(x) FROM (SELECT 9 x UNION ALL SELECT 10)").fetchall())
