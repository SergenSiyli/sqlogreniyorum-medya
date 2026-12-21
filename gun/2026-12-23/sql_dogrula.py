import sqlite3
c = sqlite3.connect(':memory:')
# 23 Aralık 18:00 Gün 30/30 Sorgu çalışma sırası: WHERE toplamdan önce çalışır
c.executescript('''create table siparis(musteri text, tutar int);
insert into siparis values ('Ali',1200),('Ali',300),('Ece',600),('Ece',700),('Can',500),('Can',650),('Deniz',900);''')
print('siparis:', c.execute('select * from siparis').fetchall())
print('toplamlar:', c.execute('select musteri, sum(tutar) from siparis group by musteri order by musteri').fetchall())
print('EKRAN YANLIS:', c.execute("SELECT musteri, SUM(tutar)\nFROM siparis WHERE tutar > 1000\nGROUP BY musteri;").fetchall())
print('EKRAN DOGRU:', c.execute("SELECT musteri, SUM(tutar)\nFROM siparis GROUP BY musteri\nHAVING SUM(tutar) > 1000;").fetchall())
print('SORU > 1200 (B: 2):', c.execute("SELECT musteri, SUM(tutar) FROM siparis GROUP BY musteri HAVING SUM(tutar) > 1200;").fetchall())
c.executescript("create table t(tutar int); insert into t values (100),(200),(300);")
print('ANKET WHERE tutar > 150 SUM:', c.execute("SELECT SUM(tutar) FROM t WHERE tutar > 150;").fetchall())
