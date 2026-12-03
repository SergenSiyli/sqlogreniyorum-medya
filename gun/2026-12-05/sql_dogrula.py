import sqlite3
c = sqlite3.connect(':memory:')
# Reels 5 Aralık 18:00: Gün 12/30 SUM — SUM('tutar') tırnak hatası → 0.0
c.executescript('''create table satis(kasiyer text, tutar int);
insert into satis values ('Ayşe',1200),('Can',850),('Ece',600),('Mert',950);''')
print('tablo:', c.execute('select * from satis').fetchall())
print("EKRAN YANLIS:", c.execute("SELECT SUM('tutar')\nFROM satis;").fetchall())
print("NEDEN 'tutar' metni sayıya:", c.execute("SELECT 'tutar' + 0").fetchall())
print("EKRAN DOGRU:", c.execute("SELECT SUM(tutar)\nFROM satis;").fetchall())
print("YORUM SUM(tutar) WHERE tutar > 900:", c.execute("SELECT SUM(tutar) FROM satis WHERE tutar > 900;").fetchall())
print("GUNAYDIN SUM bos tablo:", c.execute("SELECT SUM(tutar) FROM satis WHERE tutar > 5000").fetchall())
print("ANKET SUM(x) 1,NULL,2:", c.execute("SELECT SUM(x) FROM (SELECT 1 x UNION ALL SELECT NULL UNION ALL SELECT 2)").fetchall())
