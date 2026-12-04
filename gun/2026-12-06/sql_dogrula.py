import sqlite3
c = sqlite3.connect(':memory:')
# Reels 6 Aralık 18:00: Gün 13/30 AVG — tarih = '2026-12' → hiç satır yok → AVG NULL
c.executescript('''create table satis(tarih text, tutar int);
insert into satis values ('2026-11-29',400),('2026-12-01',300),('2026-12-02',500),('2026-12-03',700);''')
print('tablo:', c.execute('select * from satis').fetchall())
print("EKRAN YANLIS:", c.execute("SELECT AVG(tutar) FROM satis\nWHERE tarih = '2026-12';").fetchall())
print("NEDEN eslesen satir:", c.execute("SELECT COUNT(*) FROM satis WHERE tarih = '2026-12';").fetchall())
print("EKRAN DOGRU:", c.execute("SELECT AVG(tutar) FROM satis\nWHERE tarih LIKE '2026-12%';").fetchall())
print("YORUM AVG tum tablo:", c.execute("SELECT AVG(tutar) FROM satis;").fetchall())
print("GUNAYDIN AVG(x) 2,4,NULL:", c.execute("SELECT AVG(x) FROM (SELECT 2 x UNION ALL SELECT 4 UNION ALL SELECT NULL)").fetchall())
print("ANKET AVG(x) 1,2:", c.execute("SELECT AVG(x) FROM (SELECT 1 x UNION ALL SELECT 2)").fetchall())
