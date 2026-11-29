import sqlite3
c = sqlite3.connect(':memory:')
# Reels 1 Aralık 18:00: 30 Günde SQL · Gün 8/30 LIKE — joker % unutulunca LIKE 'Ah' = 'Ah' gibi davranır
c.executescript('''create table musteri(ad text);
insert into musteri values ('Ahmet'),('Ayşe'),('Ahu'),('Mehmet'),('Can');''')
print('tablo:', c.execute('select * from musteri').fetchall())
print('EKRAN YANLIS:', c.execute("SELECT ad FROM musteri\nWHERE ad LIKE 'Ah';").fetchall())
print('NEDEN (= ile aynı):', c.execute("SELECT ad FROM musteri WHERE ad = 'Ah';").fetchall())
print('EKRAN DOGRU:', c.execute("SELECT ad FROM musteri\nWHERE ad LIKE 'Ah%';").fetchall())
print('EKRAN YORUM %met:', c.execute("SELECT COUNT(*) FROM musteri WHERE ad LIKE '%met';").fetchall(), c.execute("SELECT ad FROM musteri WHERE ad LIKE '%met';").fetchall())
c.executescript("create table t(ad text); insert into t values ('Ali'),(NULL);")
print('GUNAYDIN LIKE % NULL getirir mi:', c.execute("SELECT ad FROM t WHERE ad LIKE '%'").fetchall())
print("ANKET 'Kalem' LIKE 'K_l%':", c.execute("SELECT 'Kalem' LIKE 'K_l%'").fetchall())
