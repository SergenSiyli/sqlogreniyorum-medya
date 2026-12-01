import sqlite3
c = sqlite3.connect(':memory:')
# Reels 3 Aralık 18:00: Gün 10/30 BETWEEN — sınırlar ters → 0 satır
c.executescript('''create table urun(ad text, fiyat int);
insert into urun values ('Kulaklık',80),('Mouse',50),('Klavye',120),('Kablo',30),('Hoparlör',100);''')
print('tablo:', c.execute('select * from urun').fetchall())
print('EKRAN YANLIS:', c.execute("SELECT ad FROM urun\nWHERE fiyat BETWEEN 100 AND 50;").fetchall())
print('NEDEN (100<=fiyat AND fiyat<=50):', c.execute("SELECT ad FROM urun WHERE fiyat >= 100 AND fiyat <= 50").fetchall())
print('EKRAN DOGRU:', c.execute("SELECT ad FROM urun\nWHERE fiyat BETWEEN 50 AND 100;").fetchall())
print('YORUM NOT BETWEEN:', c.execute("SELECT COUNT(*) FROM urun WHERE fiyat NOT BETWEEN 50 AND 100;").fetchall(), c.execute("SELECT ad FROM urun WHERE fiyat NOT BETWEEN 50 AND 100;").fetchall())
print('GUNAYDIN 5 BETWEEN 1 AND 5:', c.execute("SELECT 5 BETWEEN 1 AND 5").fetchall())
print('ANKET NULL BETWEEN 1 AND 5:', c.execute("SELECT NULL BETWEEN 1 AND 5").fetchall())
