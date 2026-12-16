import sqlite3
c = sqlite3.connect(':memory:')
# 18 Aralık 18:00 Gün 25/30 ROW_NUMBER: PARTITION BY unutulunca her müşterinin son siparişi yerine tek satır
c.executescript('''create table siparis(musteri text, tarih text, tutar integer);
insert into siparis values ('Ali','2026-12-01',300),('Ali','2026-12-10',450),
('Ece','2026-12-05',200),('Ece','2026-12-14',520),('Can','2026-12-08',150),
('Deniz','2026-12-02',380),('Deniz','2026-12-15',600);''')
print('siparis:', c.execute('select * from siparis').fetchall())
print('musteri sayisi:', c.execute('select count(distinct musteri) from siparis').fetchall())
print('EKRAN YANLIS (PARTITION BY yok):', c.execute("""SELECT musteri, tutar FROM (
  SELECT *, ROW_NUMBER() OVER (
    ORDER BY tarih DESC) AS rn
  FROM siparis) WHERE rn = 1;""").fetchall())
print('EKRAN DOGRU (PARTITION BY musteri):', c.execute("""SELECT musteri, tutar FROM (
  SELECT *, ROW_NUMBER() OVER (
    PARTITION BY musteri
    ORDER BY tarih DESC) AS rn
  FROM siparis) WHERE rn = 1;""").fetchall())
print('YORUM rn <= 2 (B=7 satir dogru):', len(c.execute("""SELECT musteri, tutar FROM (
  SELECT *, ROW_NUMBER() OVER (
    PARTITION BY musteri
    ORDER BY tarih DESC) AS rn
  FROM siparis) WHERE rn <= 2;""").fetchall()))
c.executescript("create table t(tutar int); insert into t values (100),(100),(200);")
print('ANKET 200 un ROW_NUMBER (ORDER BY tutar):', c.execute("SELECT tutar, ROW_NUMBER() OVER (ORDER BY tutar) FROM t").fetchall())
print('GUNAYDIN mini: grup basina numara -> PARTITION BY (B)')
