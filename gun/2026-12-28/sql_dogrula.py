import sqlite3
c = sqlite3.connect(":memory:")
c.executescript("""CREATE TABLE siparis(id INTEGER, musteri TEXT, tutar INTEGER);
INSERT INTO siparis VALUES (1,'Ece',2400),(2,'Can',3100),(3,'Mert',2400),(4,'Deniz',1850);
CREATE TABLE odeme(id INTEGER, siparis_id INTEGER, taksit INTEGER, tutar INTEGER);
INSERT INTO odeme VALUES (1,1,1,2400),(2,2,1,1550),(3,2,2,1550),(4,3,1,800),(5,3,2,800),(6,3,3,800);""")
print("siparis:", c.execute("SELECT * FROM siparis").fetchall())
print("odeme:", c.execute("SELECT * FROM odeme").fetchall())
Y = """SELECT SUM(s.tutar) FROM siparis s
JOIN odeme o
  ON o.siparis_id = s.id;"""
print("YANLIŞ SUM:", c.execute(Y).fetchone())
print("JOIN satırları:", c.execute("SELECT s.musteri, o.taksit, s.tutar FROM siparis s JOIN odeme o ON o.siparis_id = s.id ORDER BY s.id, o.taksit").fetchall())
D = """SELECT SUM(tutar) FROM siparis
WHERE id IN (
  SELECT siparis_id FROM odeme);"""
print("DOĞRU SUM:", c.execute(D).fetchone(), "sipariş sayısı:", c.execute(D.replace("SUM(tutar)","COUNT(*)")).fetchone())
print("Tüm siparişler SUM (ödenmemiş dahil):", c.execute("SELECT SUM(tutar) FROM siparis").fetchone())
print("JOIN COUNT(*):", c.execute("SELECT COUNT(*) FROM siparis s JOIN odeme o ON o.siparis_id = s.id").fetchone())
print("Mert JOIN satır sayısı (anket, 3 taksit):", c.execute("SELECT COUNT(*) FROM siparis s JOIN odeme o ON o.siparis_id=s.id WHERE s.musteri='Mert'").fetchone())
print("Reels sorusu SELECT COUNT(*) FROM siparis s JOIN odeme o ON o.siparis_id = s.id WHERE s.musteri = 'Can';",
      c.execute("SELECT COUNT(*) FROM siparis s JOIN odeme o ON o.siparis_id = s.id WHERE s.musteri = 'Can'").fetchone())
print("Anket Mert SUM(s.tutar) JOIN:", c.execute("SELECT SUM(s.tutar) FROM siparis s JOIN odeme o ON o.siparis_id=s.id WHERE s.musteri='Mert'").fetchone())
