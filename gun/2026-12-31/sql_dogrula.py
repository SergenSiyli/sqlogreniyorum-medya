import sqlite3
c = sqlite3.connect(":memory:")
c.executescript("""CREATE TABLE musteri(id INTEGER, ad TEXT);
CREATE TABLE siparis(id INTEGER, musteri_id INTEGER, tutar INTEGER);
INSERT INTO musteri VALUES (1,'Ayşe'),(2,'Mehmet'),(3,'Can'),(4,'Ece'),(5,'Zeynep'),(6,'Burak'),(7,'Selin');
INSERT INTO siparis VALUES (1,1,400),(2,1,250),(3,2,900),(4,3,300),(5,4,650),(6,2,150),(7,1,500);""")
Y = """SELECT m.ad FROM musteri m
LEFT JOIN siparis s ON s.musteri_id = m.id
GROUP BY m.ad HAVING COUNT(*) = 0;"""
D = """SELECT m.ad FROM musteri m
LEFT JOIN siparis s ON s.musteri_id = m.id
GROUP BY m.ad HAVING COUNT(s.id) = 0;"""
print("YANLIŞ:", c.execute(Y).fetchall())
print("DOĞRU:", c.execute(D).fetchall())
print("Kişi başı COUNT(*) / COUNT(s.id):", c.execute("""SELECT m.ad, COUNT(*), COUNT(s.id) FROM musteri m
LEFT JOIN siparis s ON s.musteri_id = m.id GROUP BY m.id ORDER BY m.id""").fetchall())
print("LEFT JOIN Zeynep satırı:", c.execute("SELECT m.ad, s.id, s.tutar FROM musteri m LEFT JOIN siparis s ON s.musteri_id=m.id WHERE m.ad='Zeynep'").fetchall())
print("Reels sorusu COUNT(*) Zeynep:", c.execute("SELECT COUNT(*) FROM musteri m LEFT JOIN siparis s ON s.musteri_id = m.id WHERE m.ad = 'Zeynep'").fetchone())
print("Anket: Cem için COUNT(*):")
k = sqlite3.connect(":memory:")
k.executescript("""CREATE TABLE musteri(id INTEGER, ad TEXT); CREATE TABLE siparis(id INTEGER, musteri_id INTEGER);
INSERT INTO musteri VALUES (1,'Ali'),(2,'Cem'); INSERT INTO siparis VALUES (1,1),(2,1);""")
print("  ", k.execute("SELECT m.ad, COUNT(*), COUNT(s.id) FROM musteri m LEFT JOIN siparis s ON s.musteri_id=m.id GROUP BY m.ad").fetchall())
# 9/30 ön kontrol (1 Ocak): kargo NULL → SUM(tutar + kargo) ciro düşer
z = sqlite3.connect(":memory:")
z.executescript("""CREATE TABLE siparis(id INTEGER, tutar INTEGER, kargo INTEGER);
INSERT INTO siparis VALUES (1,400,50),(2,900,NULL),(3,300,50),(4,1200,NULL),(5,650,50);""")
print("9/30 ön: SUM(tutar)", z.execute("SELECT SUM(tutar) FROM siparis").fetchone(),
      "| SUM(tutar+kargo)", z.execute("SELECT SUM(tutar + kargo) FROM siparis").fetchone(),
      "| COALESCE", z.execute("SELECT SUM(tutar + COALESCE(kargo,0)) FROM siparis").fetchone())
