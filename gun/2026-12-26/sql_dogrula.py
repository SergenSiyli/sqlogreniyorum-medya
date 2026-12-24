import sqlite3
def db():
    c = sqlite3.connect(":memory:")
    c.executescript("""CREATE TABLE musteri(id INTEGER, musteri TEXT, bakiye INTEGER);
    INSERT INTO musteri VALUES (1,'Ali',1200),(2,'Ece',450),(3,'Can',800),(4,'Deniz',300),(5,'Mert',950),(6,'Ayşe',650);""")
    return c
c = db()
print("Tablo:", c.execute("SELECT * FROM musteri").fetchall(), "toplam bakiye", c.execute("SELECT SUM(bakiye) FROM musteri").fetchone())
# YANLIŞ: noktalı virgül tablo adından sonra
try:
    c.executescript("DELETE FROM musteri;\nWHERE id = 4;")
except Exception as e:
    print("Hata:", type(e).__name__, e)
print("Yanlış sonrası COUNT(*):", c.execute("SELECT COUNT(*) FROM musteri").fetchone())
# DOĞRU
c = db()
print("Önce SELECT:", c.execute("SELECT * FROM musteri WHERE id = 4").fetchall())
cur = c.execute("DELETE FROM musteri\nWHERE id = 4;"); print("Silinen:", cur.rowcount)
print("Kalan:", c.execute("SELECT COUNT(*) FROM musteri").fetchone(), c.execute("SELECT musteri FROM musteri").fetchall())
# BEGIN/ROLLBACK
c = db(); c.isolation_level=None
c.execute("BEGIN"); c.execute("DELETE FROM musteri"); c.execute("ROLLBACK")
print("ROLLBACK sonrası:", c.execute("SELECT COUNT(*) FROM musteri").fetchone())
# Son kart sorusu
c = db(); c.execute("DELETE FROM musteri WHERE id > 4"); print("id > 4 silince kalan:", c.execute("SELECT COUNT(*) FROM musteri").fetchone())
# Anket: id = NULL
c = db(); cur=c.execute("DELETE FROM musteri WHERE id = NULL"); print("WHERE id = NULL silinen:", cur.rowcount)
