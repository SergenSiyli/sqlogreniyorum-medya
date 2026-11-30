import sqlite3
c = sqlite3.connect(':memory:')
# Reels 2 Aralık 18:00: Gün 9/30 IS NULL — = NULL → 0 satır
c.executescript('''create table musteri(ad text, telefon text);
insert into musteri values ('Ayşe','0532 111'),('Can',NULL),('Ece','0544 222'),('Mert',NULL),('Deniz','0505 333');''')
print('tablo:', c.execute('select * from musteri').fetchall())
print('EKRAN YANLIS:', c.execute("SELECT ad FROM musteri\nWHERE telefon = NULL;").fetchall())
print('NEDEN NULL = NULL:', c.execute("SELECT NULL = NULL, 'x' = NULL").fetchall())
print('EKRAN DOGRU:', c.execute("SELECT ad FROM musteri\nWHERE telefon IS NULL;").fetchall())
print('YORUM IS NOT NULL:', c.execute("SELECT COUNT(*) FROM musteri WHERE telefon IS NOT NULL;").fetchall())
# Karusel Kopya Kâğıdı #4: 10 fonksiyon
c.executescript('''create table siparis(id int, musteri text, sehir text, tutar int);
insert into siparis values (1,'Ayşe','Ankara',120),(2,'Can','İzmir',80),(3,'Ece','Ankara',NULL),(4,'Mert','Bursa',300),(5,'Deniz','İzmir',45);''')
print('siparis:', c.execute('select * from siparis').fetchall())
print('COUNT(*), COUNT(tutar):', c.execute("SELECT COUNT(*), COUNT(tutar) FROM siparis;").fetchall())
print('SUM, AVG:', c.execute("SELECT SUM(tutar), AVG(tutar) FROM siparis;").fetchall())
print('MIN, MAX:', c.execute("SELECT MIN(tutar), MAX(tutar) FROM siparis;").fetchall())
print('ROUND AVG 1:', c.execute("SELECT ROUND(AVG(tutar), 1) FROM siparis;").fetchall())
print('COALESCE:', c.execute("SELECT musteri, COALESCE(tutar, 0) FROM siparis WHERE id = 3;").fetchall())
print('AVG COALESCE:', c.execute("SELECT AVG(COALESCE(tutar, 0)) FROM siparis;").fetchall())
print('LENGTH:', c.execute("SELECT LENGTH(sehir) FROM siparis WHERE id = 1;").fetchall())
print('SUBSTR:', c.execute("SELECT SUBSTR(musteri, 1, 2) FROM siparis WHERE id = 5;").fetchall())
print('CAST:', c.execute("SELECT CAST('42' AS INTEGER) + 1;").fetchall(), c.execute("SELECT '42' || 1;").fetchall())
print('GUNAYDIN NULL = NULL:', c.execute("SELECT NULL = NULL").fetchall())
print('ANKET COUNT(NULL):', c.execute("SELECT COUNT(NULL)").fetchall())
