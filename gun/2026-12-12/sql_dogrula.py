import sqlite3
c = sqlite3.connect(':memory:')
# 12 Aralık 18:00 Gün 19/30 UNION: iki ayın siparişleri birleşince aynı (musteri, tutar) satırları sessizce silinir
c.executescript('''create table ocak(musteri text, tutar integer);
insert into ocak values ('Ali',100),('Ece',250),('Can',400);
create table subat(musteri text, tutar integer);
insert into subat values ('Ali',100),('Mert',300),('Ece',250);''')
print('ocak:', c.execute('select * from ocak').fetchall())
print('subat:', c.execute('select * from subat').fetchall())
print('EKRAN YANLIS UNION:', c.execute("SELECT musteri, tutar FROM ocak\nUNION\nSELECT musteri, tutar FROM subat;").fetchall())
print('EKRAN DOGRU UNION ALL:', c.execute("SELECT musteri, tutar FROM ocak\nUNION ALL\nSELECT musteri, tutar FROM subat;").fetchall())
print('Toplam UNION:', c.execute("SELECT SUM(tutar) FROM (SELECT musteri, tutar FROM ocak UNION SELECT musteri, tutar FROM subat)").fetchall(),
      'UNION ALL:', c.execute("SELECT SUM(tutar) FROM (SELECT musteri, tutar FROM ocak UNION ALL SELECT musteri, tutar FROM subat)").fetchall())
print('YORUM musteri UNION:', c.execute("SELECT musteri FROM ocak UNION SELECT musteri FROM subat;").fetchall())
print('YORUM musteri UNION ALL (yanlis sik):', c.execute("SELECT musteri FROM ocak UNION ALL SELECT musteri FROM subat;").fetchall())
print('ANKET SELECT NULL UNION SELECT NULL:', c.execute("SELECT NULL UNION SELECT NULL").fetchall())
print('GUNAYDIN mini SELECT 1 UNION SELECT 1:', c.execute("SELECT 1 UNION SELECT 1").fetchall())

# 12 Aralık 12:30 NULL derleme (yeni tablolar)
c.executescript('''create table kisi(ad text, tel text);
insert into kisi values ('Aylin','555'),('Baran',NULL),('Cem','532'),('Duru',NULL);
create table kargo(sid integer, takip text);
insert into kargo values (1,'TR1'),(2,NULL),(3,'TR3'),(4,NULL),(5,NULL);
create table satis(tarih text, tutar integer);
insert into satis values ('2026-12-01',400),('2026-12-05',600),('2026-11-30',300);
create table odev(ad text, puan integer);
insert into odev values ('Ali',80),('Ece',40),('Can',NULL);''')
print('kisi:', c.execute('select * from kisi').fetchall())
print('1 YANLIS tel = NULL:', c.execute("SELECT ad FROM kisi WHERE tel = NULL;").fetchall())
print('1 DOGRU tel IS NULL:', c.execute("SELECT ad FROM kisi WHERE tel IS NULL;").fetchall())
print('kargo:', c.execute('select * from kargo').fetchall())
print('2 YANLIS COUNT(takip) WHERE takip IS NULL:', c.execute("SELECT COUNT(takip) FROM kargo WHERE takip IS NULL;").fetchall())
print('2 DOGRU COUNT(*):', c.execute("SELECT COUNT(*) FROM kargo WHERE takip IS NULL;").fetchall())
print('satis:', c.execute('select * from satis').fetchall())
print("3 YANLIS AVG tarih = '2026-12':", c.execute("SELECT AVG(tutar) FROM satis WHERE tarih = '2026-12';").fetchall())
print("3 DOGRU LIKE '2026-12%':", c.execute("SELECT AVG(tutar) FROM satis WHERE tarih LIKE '2026-12%';").fetchall())
print('odev:', c.execute('select * from odev').fetchall())
print('4 YANLIS AVG(puan):', c.execute("SELECT AVG(puan) FROM odev;").fetchall())
print('4 DOGRU AVG(COALESCE(puan,0)):', c.execute("SELECT ROUND(AVG(COALESCE(puan, 0)),1) FROM odev;").fetchall())
