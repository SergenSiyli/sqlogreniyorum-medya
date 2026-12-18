import sqlite3
c = sqlite3.connect(':memory:')
# ===== 18:00 Gün 27/30 LAG: WHERE pencere fonksiyonundan ÖNCE çalışır → LAG yalnız Aralık'ı görür → NULL
c.executescript('''create table ciro(ay text, tutar integer);
insert into ciro values ('2026-09',4000),('2026-10',5000),('2026-11',4500),('2026-12',6000);''')
print('ciro:', c.execute('select * from ciro').fetchall())
print('LAG tum tablo:', c.execute('select ay, tutar, LAG(tutar) OVER (ORDER BY ay), tutar - LAG(tutar) OVER (ORDER BY ay) from ciro').fetchall())
print('EKRAN YANLIS:', c.execute("""SELECT ay, tutar - LAG(tutar)
  OVER (ORDER BY ay) AS artis
FROM ciro
WHERE ay = '2026-12';""").fetchall())
print('EKRAN DOGRU:', c.execute("""SELECT * FROM (
  SELECT ay, tutar - LAG(tutar)
    OVER (ORDER BY ay) AS artis
  FROM ciro) WHERE ay = '2026-12';""").fetchall())
print('AB doğrusunda ay = 2026-09 (A=NULL dogru, B=4000):', c.execute("""SELECT * FROM (
  SELECT ay, tutar - LAG(tutar)
    OVER (ORDER BY ay) AS artis
  FROM ciro) WHERE ay = '2026-09';""").fetchall())
c.executescript("create table a(ay text, tutar int); insert into a values ('01',100),('02',150),('03',120);")
print('ANKET ilk satirda LAG (NULL):', c.execute("select ay, LAG(tutar) OVER (ORDER BY ay) from a").fetchall())
print('GUNAYDIN mini: onceki satirin degeri -> LAG (A)')

# ===== 12:30 derleme: raporundan sessizce veri silen 4 hata
c.executescript('''create table musteri(id int, ad text);
insert into musteri values (1,'Ali'),(2,'Ece'),(3,'Can'),(4,'Mert');
create table siparis(mid int, ay text, tutar int);
insert into siparis values (1,'2026-12',300),(2,'2026-12',450),(1,'2026-11',200),(NULL,'2026-12',120);''')
print('musteri:', c.execute('select * from musteri').fetchall())
print('siparis:', c.execute('select * from siparis').fetchall())
print('H1 YANLIS NOT IN:', c.execute("""SELECT ad FROM musteri
WHERE id NOT IN
  (SELECT mid FROM siparis);""").fetchall())
print('H1 DOGRU NOT EXISTS:', c.execute("""SELECT ad FROM musteri m WHERE NOT EXISTS
  (SELECT 1 FROM siparis s WHERE s.mid = m.id);""").fetchall())
print('H2 YANLIS LEFT JOIN+WHERE:', c.execute("""SELECT ad, tutar FROM musteri m
LEFT JOIN siparis s ON s.mid = m.id
WHERE s.ay = '2026-12';""").fetchall())
print('H2 DOGRU AND ON:', c.execute("""SELECT ad, tutar FROM musteri m
LEFT JOIN siparis s ON s.mid = m.id AND s.ay = '2026-12';""").fetchall())
c.executescript('''create table satis(tarih text, tutar int);
insert into satis values ('2026-11-05 10:12',1200),('2026-11-18 09:40',900),('2026-11-30 19:25',1700),('2026-12-01 11:05',700);''')
print('satis:', c.execute('select * from satis').fetchall())
print('H3 YANLIS <= 30:', c.execute("SELECT SUM(tutar) FROM satis WHERE tarih <= '2026-11-30';").fetchall())
print('H3 DOGRU < 12-01:', c.execute("SELECT SUM(tutar) FROM satis WHERE tarih < '2026-12-01';").fetchall())
c.executescript('''create table fatura(no int, kesildi text);
insert into fatura values (101,'2026-12-02'),(102,NULL),(103,'2026-12-05'),(104,NULL);''')
print('H4 YANLIS = NULL:', c.execute("SELECT no FROM fatura WHERE kesildi = NULL;").fetchall())
print('H4 DOGRU IS NULL:', c.execute("SELECT no FROM fatura WHERE kesildi IS NULL;").fetchall())
