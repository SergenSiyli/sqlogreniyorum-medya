import sqlite3
def db():
    c = sqlite3.connect(":memory:")
    c.executescript("""CREATE TABLE fatura(id INTEGER, musteri TEXT, tarih TEXT, tutar INTEGER);
    INSERT INTO fatura VALUES
    (1,'Ali','2026-11-30 22:10',900),
    (2,'Ece','2026-12-01 09:15',2400),
    (3,'Can','2026-12-12 14:30',3100),
    (4,'Deniz','2026-12-20 11:05',1850),
    (5,'Mert','2026-12-31 10:40',4200),
    (6,'Ayşe','2026-12-31 19:25',2650),
    (7,'Selin','2027-01-01 00:20',1300);""")
    return c
c = db()
for r in c.execute("SELECT * FROM fatura"): print(r)
Y = "SELECT SUM(tutar) FROM fatura\nWHERE tarih BETWEEN '2026-12-01'\n    AND '2026-12-31';"
print("YANLIŞ SUM:", c.execute(Y).fetchone(), "satirlar:", c.execute(Y.replace("SUM(tutar)","musteri")).fetchall())
D = "SELECT SUM(tutar) FROM fatura\nWHERE tarih >= '2026-12-01'\n  AND tarih <  '2027-01-01';"
print("DOĞRU SUM:", c.execute(D).fetchone(), "satirlar:", c.execute(D.replace("SUM(tutar)","musteri")).fetchall())
print("Kaybolan:", c.execute("SELECT musteri,tarih,tutar FROM fatura WHERE tarih > '2026-12-31' AND tarih < '2027-01-01'").fetchall())
print("Karşılaştırma '2026-12-31 10:40' <= '2026-12-31':", c.execute("SELECT '2026-12-31 10:40' <= '2026-12-31'").fetchone())
print("Soru WHERE tarih = '2026-12-31' satır:", c.execute("SELECT COUNT(*) FROM fatura WHERE tarih = '2026-12-31'").fetchone())
