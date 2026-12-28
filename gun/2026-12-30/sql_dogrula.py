import sqlite3
def yeni():
    c = sqlite3.connect(":memory:")
    c.executescript("""CREATE TABLE siparis(id INTEGER, musteri TEXT, tutar INTEGER);
INSERT INTO siparis VALUES (1,'Ayşe',400),(2,'Mehmet',250),(3,'Ayşe',900),(4,'Can',300),(5,'Ece',650),
(6,'Ayşe',150),(7,'Mehmet',500),(8,'Deniz',1200),(9,'Can',200),(10,'Ayşe',350),(11,'Mehmet',450),
(12,'Ece',100),(13,'Ayşe',800),(14,'Can',700),(15,'Mehmet',300);""")
    return c
c = yeni()
print("siparis:", c.execute("SELECT * FROM siparis").fetchall())
print("YANLIŞ SELECT COUNT(musteri) FROM siparis;", c.execute("SELECT COUNT(musteri) FROM siparis").fetchone())
print("Kim kaç kez:", c.execute("SELECT musteri, COUNT(*) FROM siparis GROUP BY musteri ORDER BY COUNT(*) DESC").fetchall())
print("DOĞRU SELECT COUNT(DISTINCT musteri) FROM siparis;", c.execute("SELECT COUNT(DISTINCT musteri) FROM siparis").fetchone())
print("Reels sorusu: COUNT(DISTINCT musteri) WHERE musteri <> 'Ayşe'", c.execute("SELECT COUNT(DISTINCT musteri) FROM siparis WHERE musteri <> 'Ayşe'").fetchone(),
      "| COUNT(musteri) aynı WHERE:", c.execute("SELECT COUNT(musteri) FROM siparis WHERE musteri <> 'Ayşe'").fetchone())
print("Anket: COUNT(DISTINCT musteri) WHERE musteri='Ayşe'", c.execute("SELECT COUNT(DISTINCT musteri) FROM siparis WHERE musteri='Ayşe'").fetchone(),
      "| COUNT(musteri):", c.execute("SELECT COUNT(musteri) FROM siparis WHERE musteri='Ayşe'").fetchone())
# 8/30 ön kontrol (31 Aralık): LEFT JOIN + COUNT(*) sipariş vermeyeni 1 sayar
k = sqlite3.connect(":memory:")
k.executescript("""CREATE TABLE musteri(id INTEGER, ad TEXT); CREATE TABLE sip(id INTEGER, musteri_id INTEGER);
INSERT INTO musteri VALUES (1,'Ali'),(2,'Bora'),(3,'Cem'); INSERT INTO sip VALUES (1,1),(2,1);""")
print("8/30 ön: COUNT(*) HAVING = 0:", k.execute("SELECT m.ad, COUNT(*) FROM musteri m LEFT JOIN sip s ON s.musteri_id=m.id GROUP BY m.ad HAVING COUNT(*)=0").fetchall(),
      "| COUNT(s.id)=0:", k.execute("SELECT m.ad FROM musteri m LEFT JOIN sip s ON s.musteri_id=m.id GROUP BY m.ad HAVING COUNT(s.id)=0").fetchall())
