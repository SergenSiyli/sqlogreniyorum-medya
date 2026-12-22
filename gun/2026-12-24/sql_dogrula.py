import sqlite3
c = sqlite3.connect(':memory:')
# 24 Aralık 18:00 tekil SQL hatası: <> 'iptal' NULL durumlu siparişleri atar
c.executescript('''create table siparis(musteri text, durum text, tutar int);
insert into siparis values ('Ali','teslim',400),('Ece','iptal',250),('Can',NULL,300),('Deniz','teslim',500),('Mert',NULL,350),('Ayşe','kargoda',200);''')
print('siparis:', c.execute('select * from siparis').fetchall())
print('EKRAN YANLIS:', c.execute("SELECT musteri, tutar FROM siparis\nWHERE durum <> 'iptal';").fetchall())
print('YANLIS TOPLAM:', c.execute("SELECT SUM(tutar) FROM siparis WHERE durum <> 'iptal';").fetchall())
print('EKRAN DOGRU:', c.execute("SELECT musteri, tutar FROM siparis\nWHERE durum <> 'iptal' OR durum IS NULL;").fetchall())
print('DOGRU TOPLAM:', c.execute("SELECT SUM(tutar) FROM siparis WHERE durum <> 'iptal' OR durum IS NULL;").fetchall())
print("NULL <> 'iptal' ->", c.execute("SELECT NULL <> 'iptal';").fetchall())
print("SORU = 'iptal' OR <> 'iptal' COUNT (B: 4):", c.execute("SELECT COUNT(*) FROM siparis WHERE durum = 'iptal' OR durum <> 'iptal';").fetchall())
print("ANKET SELECT 'iptal' <> NULL:", c.execute("SELECT 'iptal' <> NULL;").fetchall())
