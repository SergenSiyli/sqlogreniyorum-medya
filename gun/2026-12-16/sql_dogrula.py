import sqlite3
c = sqlite3.connect(':memory:')
# 16 Aralık 18:00 Gün 23/30 COALESCE: fiyat + kargo, kargo NULL → toplam NULL
c.executescript('''create table siparis(musteri text, fiyat integer, kargo integer);
insert into siparis values ('Ali',100,30),('Ece',250,NULL),('Can',80,20),('Deniz',400,NULL),('Mert',60,25);''')
print('siparis:', c.execute('select * from siparis').fetchall())
print('EKRAN YANLIS fiyat + kargo:', c.execute("SELECT musteri,\n  fiyat + kargo AS toplam\nFROM siparis;").fetchall())
print('EKRAN DOGRU COALESCE(kargo, 0):', c.execute("SELECT musteri,\n  fiyat + COALESCE(kargo, 0)\n  AS toplam FROM siparis;").fetchall())
print('SUM yanlis/dogru:', c.execute("SELECT SUM(fiyat + kargo), SUM(fiyat + COALESCE(kargo,0)) FROM siparis").fetchall())
print("YORUM COALESCE(0, kargo) Ali (B=100 dogru):", c.execute("SELECT fiyat + COALESCE(0, kargo)\nFROM siparis WHERE musteri = 'Ali';").fetchall())
print("ANKET SELECT 5 + COALESCE(NULL, 0) + NULL:", c.execute("SELECT 5 + COALESCE(NULL, 0) + NULL;").fetchall())
