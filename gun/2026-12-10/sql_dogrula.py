import sqlite3
c = sqlite3.connect(':memory:')
# Reels 10 Aralık 18:00: Gün 17/30 JOIN — INNER JOIN siparişi olmayan müşteriyi sessizce düşürür; doğrusu LEFT JOIN
c.executescript('''create table musteri(mid integer, ad text);
insert into musteri values (1,'Ali'),(2,'Ayşe'),(3,'Can'),(4,'Ece'),(5,'Mert');
create table siparis(mid integer, tutar integer);
insert into siparis values (1,250),(2,400),(4,150);''')
print('musteri:', c.execute('select * from musteri').fetchall())
print('siparis:', c.execute('select * from siparis').fetchall())
print("EKRAN YANLIS:", c.execute("SELECT ad, tutar FROM musteri\nJOIN siparis USING (mid);").fetchall())
print("EKRAN DOGRU:", c.execute("SELECT ad, tutar FROM musteri\nLEFT JOIN siparis USING (mid);").fetchall())
print("YORUM IS NULL:", c.execute("SELECT ad, tutar FROM musteri\nLEFT JOIN siparis USING (mid)\nWHERE tutar IS NULL;").fetchall())
c.executescript("create table m3(id integer); insert into m3 values (1),(2),(3); create table bos(id integer);")
print("ANKET LEFT JOIN bos tablo:", c.execute("SELECT COUNT(*) FROM m3 LEFT JOIN bos USING (id)").fetchall(),
      "INNER:", c.execute("SELECT COUNT(*) FROM m3 JOIN bos USING (id)").fetchall())
print("GUNAYDIN mini eslesmeyeni de getiren: LEFT JOIN satir", c.execute("SELECT COUNT(*) FROM musteri LEFT JOIN siparis USING (mid)").fetchall(), "INNER", c.execute("SELECT COUNT(*) FROM musteri JOIN siparis USING (mid)").fetchall())
