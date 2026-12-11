import sqlite3
c = sqlite3.connect(':memory:')
# 13 Aralık 18:00 Gün 20/30 NOT IN: alt sorguda tek NULL → NOT IN 0 satır
c.executescript('''create table musteri(mid integer, ad text);
insert into musteri values (1,'Aylin'),(2,'Burak'),(3,'Ceren'),(4,'Deniz'),(5,'Efe');
create table siparis(sid integer, mid integer);
insert into siparis values (101,1),(102,3),(103,NULL),(104,1);''')
print('musteri:', c.execute('select * from musteri').fetchall())
print('siparis:', c.execute('select * from siparis').fetchall())
print('siparis mid DISTINCT:', c.execute('select distinct mid from siparis').fetchall())
print('EKRAN YANLIS NOT IN:', c.execute("SELECT ad FROM musteri\nWHERE mid NOT IN (\n  SELECT mid FROM siparis);").fetchall())
print('EKRAN DOGRU IS NOT NULL:', c.execute("SELECT ad FROM musteri\nWHERE mid NOT IN (\n  SELECT mid FROM siparis\n  WHERE mid IS NOT NULL);").fetchall())
print('NOT EXISTS:', c.execute("SELECT ad FROM musteri m WHERE NOT EXISTS (SELECT 1 FROM siparis s WHERE s.mid = m.mid);").fetchall())
print('YORUM IN (A dogru):', c.execute("SELECT ad FROM musteri WHERE mid\nIN (SELECT mid FROM siparis);").fetchall())
print('ANKET SELECT 1 WHERE 5 NOT IN (1, NULL):', c.execute("SELECT 1 WHERE 5 NOT IN (1, NULL);").fetchall())
print('ANKET deger 5 NOT IN (1, NULL):', c.execute("SELECT 5 NOT IN (1, NULL);").fetchall())
