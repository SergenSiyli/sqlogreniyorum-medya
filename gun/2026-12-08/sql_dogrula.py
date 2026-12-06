import sqlite3
c = sqlite3.connect(':memory:')
# Reels 8 Aralık 18:00: Gün 15/30 GROUP BY — GROUP BY unutulunca tek satır; doğrusu GROUP BY sehir
c.executescript('''create table musteri(ad text, sehir text);
insert into musteri values ('Ayşe','İstanbul'),('Can','Ankara'),('Ece','İstanbul'),('Mert','İzmir'),('Deniz','Ankara'),('Selin','İstanbul');''')
print('tablo:', c.execute('select * from musteri').fetchall())
print("EKRAN YANLIS:", c.execute("SELECT sehir, COUNT(*)\nFROM musteri;").fetchall())
print("EKRAN DOGRU:", c.execute("SELECT sehir, COUNT(*)\nFROM musteri\nGROUP BY sehir;").fetchall())
print("YORUM GROUP BY ad satir sayisi:", len(c.execute("SELECT ad, COUNT(*) FROM musteri GROUP BY ad;").fetchall()))
c.executescript("create table t(sehir text); insert into t values ('Ankara'),('Ankara'),(NULL),(NULL);")
print("ANKET GROUP BY NULL:", c.execute("SELECT sehir, COUNT(*) FROM t GROUP BY sehir").fetchall())
print("GUNAYDIN mini: GROUP BY sehir satir:", len(c.execute("SELECT sehir FROM musteri GROUP BY sehir").fetchall()))
