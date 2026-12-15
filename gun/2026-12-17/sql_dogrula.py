import sqlite3
c = sqlite3.connect(':memory:')
# 17 Aralık 18:00 Gün 24/30 Alt sorgu: ilişkili alt sorguda takma adsız kategori = kategori → tek satır
c.executescript('''create table urun(ad text, kategori text, fiyat integer);
insert into urun values ('Telefon X','Telefon',30000),('Telefon Mini','Telefon',18000),
('Kulaklık Pro','Kulaklık',4500),('Kulaklık Lite','Kulaklık',1200),
('Laptop Air','Laptop',42000),('Laptop 15','Laptop',35000);''')
print('urun:', c.execute('select * from urun').fetchall())
print('EKRAN YANLIS kategori = kategori:', c.execute("""SELECT ad FROM urun
WHERE fiyat = (
  SELECT MAX(fiyat) FROM urun
  WHERE kategori = kategori);""").fetchall())
print('ic sorgu tek basina MAX:', c.execute("SELECT MAX(fiyat) FROM urun WHERE kategori = kategori").fetchall())
print('EKRAN DOGRU u.kategori:', c.execute("""SELECT ad FROM urun u
WHERE fiyat = (
  SELECT MAX(fiyat) FROM urun
  WHERE kategori = u.kategori);""").fetchall())
print('YORUM MIN (A=3 satir dogru):', c.execute("""SELECT ad FROM urun u
WHERE fiyat = (
  SELECT MIN(fiyat) FROM urun
  WHERE kategori = u.kategori);""").fetchall())
print('ANKET SELECT 10 > (SELECT AVG(x) FROM bos):', c.execute("create table bos(x int)").fetchall(), c.execute("SELECT 10 > (SELECT AVG(x) FROM bos);").fetchall())
print('GUNAYDIN mini: sorgu icinde sorgu -> alt sorgu (bilgi)')
