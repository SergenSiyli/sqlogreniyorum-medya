import sqlite3
c = sqlite3.connect(':memory:')
# Reels 9 Aralık 18:00: Gün 16/30 HAVING — AVG NULL'ları atlar, HAVING sessizce 0 satır; doğrusu COALESCE
c.executescript('''create table sinav(ad text, sinif text, puan integer);
insert into sinav values ('Ali','A',40),('Ayşe','A',60),('Can','A',65),('Ece','B',90),('Mert','B',NULL),('Deniz','B',NULL),('Selin','C',70),('Emre','C',60),('Zeynep','C',NULL);''')
print('tablo:', c.execute('select * from sinav').fetchall())
print("EKRAN YANLIS:", c.execute("SELECT sinif FROM sinav GROUP BY sinif\nHAVING AVG(puan) < 50;").fetchall())
print("AVG(puan) sinif:", c.execute("SELECT sinif, AVG(puan) FROM sinav GROUP BY sinif").fetchall())
print("EKRAN DOGRU:", c.execute("SELECT sinif FROM sinav GROUP BY sinif\nHAVING AVG(COALESCE(puan, 0)) < 50;").fetchall())
print("AVG(COALESCE) sinif:", c.execute("SELECT sinif, ROUND(AVG(COALESCE(puan,0)),1) FROM sinav GROUP BY sinif").fetchall())
print("YORUM HAVING AVG(puan) < 60:", c.execute("SELECT sinif FROM sinav GROUP BY sinif HAVING AVG(puan) < 60").fetchall())
c.executescript("create table g(grup text, puan integer); insert into g values ('X',NULL),('X',NULL),('X',NULL);")
print("ANKET tum NULL SUM < 10:", c.execute("SELECT grup FROM g GROUP BY grup HAVING SUM(puan) < 10").fetchall(), c.execute("SELECT SUM(puan) FROM g").fetchall())
print("GUNAYDIN mini: HAVING ile grup suzme:", c.execute("SELECT sinif FROM sinav GROUP BY sinif HAVING COUNT(*) = 3").fetchall())
