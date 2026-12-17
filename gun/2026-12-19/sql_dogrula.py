import sqlite3
c = sqlite3.connect(':memory:')
# 19 Aralık 18:00 Gün 26/30 DENSE_RANK: RANK eşitlikte numara atlar → sira <= 2'de 2. ciro seviyesi kaybolur
c.executescript('''create table satis(ad text, ciro integer);
insert into satis values ('Ali',900),('Ece',900),('Can',750),('Deniz',750),('Mert',500);''')
print('satis:', c.execute('select * from satis').fetchall())
print('RANK sutunu:', c.execute('select ad, ciro, RANK() OVER (ORDER BY ciro DESC) from satis').fetchall())
print('DENSE_RANK sutunu:', c.execute('select ad, ciro, DENSE_RANK() OVER (ORDER BY ciro DESC) from satis').fetchall())
print('EKRAN YANLIS (RANK):', c.execute("""SELECT ad, ciro FROM (
  SELECT *, RANK() OVER (
    ORDER BY ciro DESC) AS sira
  FROM satis) WHERE sira <= 2;""").fetchall())
print('EKRAN DOGRU (DENSE_RANK):', c.execute("""SELECT ad, ciro FROM (
  SELECT *, DENSE_RANK() OVER (
    ORDER BY ciro DESC) AS sira
  FROM satis) WHERE sira <= 2;""").fetchall())
print('YORUM sira = 3 DENSE_RANK (A=Mert dogru):', c.execute("""SELECT ad, ciro FROM (
  SELECT *, DENSE_RANK() OVER (
    ORDER BY ciro DESC) AS sira
  FROM satis) WHERE sira = 3;""").fetchall())
print('YORUM tuzak sira = 3 RANK (B):', c.execute("""SELECT ad FROM (SELECT *, RANK() OVER (ORDER BY ciro DESC) AS sira FROM satis) WHERE sira = 3""").fetchall())
c.executescript("create table t(ciro int); insert into t values (900),(900),(700);")
print('ANKET 700 un RANK (ORDER BY ciro DESC):', c.execute("SELECT ciro, RANK() OVER (ORDER BY ciro DESC) FROM t").fetchall())
print('GUNAYDIN mini: eşitlikte numara atlamayan -> DENSE_RANK (B)')
