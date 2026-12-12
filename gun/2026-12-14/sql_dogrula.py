import sqlite3
c = sqlite3.connect(':memory:')
# 14 Aralık 18:00 Gün 21/30 EXISTS: alt sorgu dış satıra bağlanmazsa EXISTS hep doğru → tüm tablo
c.executescript('''create table ogrenci(oid integer, ad text);
insert into ogrenci values (1,'Ayşe'),(2,'Berk'),(3,'Cem'),(4,'Defne'),(5,'Emre'),(6,'Kerem');
create table teslim(tid integer, oid integer);
insert into teslim values (11,1),(12,6),(13,1);''')
print('ogrenci:', c.execute('select * from ogrenci').fetchall())
print('teslim:', c.execute('select * from teslim').fetchall())
print('EKRAN YANLIS bagsiz EXISTS:', c.execute("SELECT ad FROM ogrenci o\nWHERE EXISTS (\n  SELECT 1 FROM teslim);").fetchall())
print('EKRAN DOGRU bagli EXISTS:', c.execute("SELECT ad FROM ogrenci o\nWHERE EXISTS (\n  SELECT 1 FROM teslim t\n  WHERE t.oid = o.oid);").fetchall())
c.execute('delete from teslim')
print('YORUM teslim bosken bagsiz EXISTS (A=0 dogru):', c.execute("SELECT ad FROM ogrenci WHERE EXISTS\n(SELECT 1 FROM teslim);").fetchall())
print('ANKET SELECT EXISTS (SELECT NULL):', c.execute("SELECT EXISTS (SELECT NULL);").fetchall())
print('GUNAYDIN mini soru: eslesen satir var mi -> EXISTS (bilgi)')
