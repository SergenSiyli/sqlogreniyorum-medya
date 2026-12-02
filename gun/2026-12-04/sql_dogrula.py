import sqlite3
c = sqlite3.connect(':memory:')
# Reels 4 Aralık 18:00: Gün 11/30 COUNT — COUNT(sütun) NULL'ları saymaz → 0
c.executescript('''create table siparis(no int, kargo text);
insert into siparis values (101,'TR123'),(102,NULL),(103,'TR456'),(104,NULL),(105,'TR789');''')
print('tablo:', c.execute('select * from siparis').fetchall())
print('EKRAN YANLIS:', c.execute("SELECT COUNT(kargo) FROM siparis\nWHERE kargo IS NULL;").fetchall())
print('NEDEN (WHERE sonrası satırlar):', c.execute("SELECT no, kargo FROM siparis WHERE kargo IS NULL").fetchall())
print('EKRAN DOGRU:', c.execute("SELECT COUNT(*) FROM siparis\nWHERE kargo IS NULL;").fetchall())
print('YORUM COUNT(kargo) tum tablo:', c.execute("SELECT COUNT(kargo) FROM siparis;").fetchall())
print('GUNAYDIN COUNT(NULL):', c.execute("SELECT COUNT(NULL)").fetchall())
print("ANKET COUNT('SQL'):", c.execute("SELECT COUNT('SQL')").fetchall())
