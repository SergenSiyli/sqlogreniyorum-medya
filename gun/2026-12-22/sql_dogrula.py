import sqlite3
c = sqlite3.connect(':memory:')
# 22 Aralık 18:00 Gün 29/30 UPDATE: %10 zam, 10/100 tam sayı bölmesi → 0 → maaşlar aynı
def kur():
    c.executescript('''drop table if exists personel; create table personel(ad text, maas int);
insert into personel values ('Ali',30000),('Ayşe',42000),('Can',28000),('Ece',35000);''')
kur()
print('personel önce:', c.execute('select * from personel').fetchall())
cur = c.execute("UPDATE personel\nSET maas = maas * (1 + 10/100);")
print('EKRAN YANLIS guncellenen satir:', cur.rowcount, '→', c.execute('select * from personel').fetchall())
print('NEDEN 10/100:', c.execute('SELECT 10/100, 1 + 10/100').fetchall())
kur()
cur = c.execute("UPDATE personel\nSET maas = maas * 110 / 100;")
print('EKRAN DOGRU (maas * 110 / 100):', cur.rowcount, '→', c.execute('select * from personel').fetchall())
kur()
cur = c.execute("UPDATE personel SET maas = maas * (1 + 10 / 100.0);")
print('A/B 100.0 (A: zam girer):', c.execute('select * from personel').fetchall())
print('ANKET SELECT 7 / 2:', c.execute('SELECT 7 / 2;').fetchall())
