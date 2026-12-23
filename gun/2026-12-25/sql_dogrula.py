import sqlite3
c = sqlite3.connect(':memory:')
# 25 Aralık 18:00 tekil SQL hatası: Excel'den gelen baş/son boşluk, = 'Ankara' eşleşmez → TRIM
c.executescript('''create table satis(bayi text, sehir text, tutar int);
insert into satis values ('Ali','Ankara',400),('Ece','İzmir',250),('Can','Ankara ',450),('Deniz','Ankara',500),('Mert',' Ankara',320),('Ayşe','Bursa',200);''')
print('satis:', c.execute('select * from satis').fetchall())
print('EKRAN YANLIS:', c.execute("SELECT bayi, tutar FROM satis\nWHERE sehir = 'Ankara';").fetchall())
print('YANLIS TOPLAM:', c.execute("SELECT SUM(tutar) FROM satis WHERE sehir = 'Ankara';").fetchall())
print('EKRAN DOGRU:', c.execute("SELECT bayi, tutar FROM satis\nWHERE TRIM(sehir) = 'Ankara';").fetchall())
print('DOGRU TOPLAM:', c.execute("SELECT SUM(tutar) FROM satis WHERE TRIM(sehir) = 'Ankara';").fetchall())
print("ANKET SELECT 'Ankara' = 'Ankara ';", c.execute("SELECT 'Ankara' = 'Ankara ';").fetchall())
print("SORU SELECT LENGTH('Ankara '); (B: 7)", c.execute("SELECT LENGTH('Ankara ');").fetchall())
print("TRIM(' Ankara ') ->", c.execute("SELECT '[' || TRIM(' Ankara ') || ']';").fetchall())
