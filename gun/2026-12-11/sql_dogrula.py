import sqlite3
c = sqlite3.connect(':memory:')
# Reels 11 Aralık 18:00: Gün 18/30 LEFT JOIN + WHERE — sağ tablonun koşulu WHERE'de olunca NULL satırlar düşer (LEFT JOIN INNER'a döner); doğrusu koşul ON'da (AND)
c.executescript('''create table personel(pid integer, ad text);
insert into personel values (1,'Selin'),(2,'Burak'),(3,'Deniz'),(4,'Kaan'),(5,'Elif');
create table izin(pid integer, yil integer, gun integer);
insert into izin values (1,2026,5),(2,2025,3),(3,2026,2);''')
print('personel:', c.execute('select * from personel').fetchall())
print('izin:', c.execute('select * from izin').fetchall())
print("EKRAN YANLIS:", c.execute("SELECT ad, gun FROM personel p\nLEFT JOIN izin i ON i.pid = p.pid\nWHERE yil = 2026;").fetchall())
print("NEDEN ara tablo (WHERE oncesi):", c.execute("SELECT ad, yil, gun FROM personel p LEFT JOIN izin i ON i.pid = p.pid").fetchall())
print("EKRAN DOGRU:", c.execute("SELECT ad, gun FROM personel p\nLEFT JOIN izin i ON i.pid = p.pid\nAND yil = 2026;").fetchall())
print("YORUM (hic izni olmayan) WHERE i.pid IS NULL:", c.execute("SELECT ad FROM personel p\nLEFT JOIN izin i ON i.pid = p.pid\nWHERE i.pid IS NULL;").fetchall())
print("ANKET NULL = 2026:", c.execute("SELECT NULL = 2026").fetchall())
print("GUNAYDIN mini: LEFT JOIN sonrasi WHERE yil = 2026 NULL satirlari atar mi? satir:", c.execute("SELECT COUNT(*) FROM personel p LEFT JOIN izin i ON i.pid=p.pid WHERE yil = 2026").fetchall(), "vs ON'da:", c.execute("SELECT COUNT(*) FROM personel p LEFT JOIN izin i ON i.pid=p.pid AND yil = 2026").fetchall())
