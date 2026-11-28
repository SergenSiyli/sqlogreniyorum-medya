import sqlite3
c = sqlite3.connect(':memory:')
# Reels 30 Kasım 18:00: 30 Günde SQL · Gün 7/30 IN — tek tırnak içinde iki şehir = tek metin
c.executescript('''create table musteri(ad text, sehir text);
insert into musteri values ('Ayşe','İstanbul'),('Can','Ankara'),('Ece','İzmir'),('Mert','İstanbul'),('Deniz','Bursa');''')
print('tablo:', c.execute('select * from musteri').fetchall())
print('EKRAN YANLIS:', c.execute("SELECT ad, sehir FROM musteri\nWHERE sehir IN ('İstanbul, Ankara');").fetchall())
print('NEDEN (= ile aynı):', c.execute("SELECT ad, sehir FROM musteri WHERE sehir = 'İstanbul, Ankara';").fetchall())
print('EKRAN DOGRU:', c.execute("SELECT ad, sehir FROM musteri\nWHERE sehir IN ('İstanbul', 'Ankara');").fetchall())
print('EKRAN YORUM:', c.execute("SELECT COUNT(*) FROM musteri WHERE sehir IN ('İzmir', 'Bursa');").fetchall())
print('GUNAYDIN 2 IN (1,2,3):', c.execute("SELECT 2 IN (1, 2, 3)").fetchall())
print('ANKET 3 NOT IN (1,2,NULL):', c.execute("SELECT 3 NOT IN (1, 2, NULL)").fetchall())
print('GUVENLIK parametreli:', c.execute("SELECT ad FROM musteri WHERE ad = ?", ("' OR '1'='1",)).fetchall(), '| yapistirma:', c.execute("SELECT ad FROM musteri WHERE ad = '' OR '1'='1'").fetchall())
