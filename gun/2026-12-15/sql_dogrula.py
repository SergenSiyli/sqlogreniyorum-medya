import sqlite3
c = sqlite3.connect(':memory:')
# 15 Aralık 18:00 Gün 22/30 CASE WHEN: basit CASE'te WHEN NULL hiç tutmaz (puan = NULL) → herkes 'Girdi'
c.executescript('''create table sinav(ad text, puan integer);
insert into sinav values ('Ayşe',85),('Berk',NULL),('Cem',40),('Defne',NULL),('Emre',70);''')
print('sinav:', c.execute('select * from sinav').fetchall())
print('EKRAN YANLIS CASE puan WHEN NULL:', c.execute("SELECT ad, CASE puan\n  WHEN NULL THEN 'Girmedi'\n  ELSE 'Girdi' END FROM sinav;").fetchall())
print('EKRAN DOGRU WHEN puan IS NULL:', c.execute("SELECT ad, CASE\n  WHEN puan IS NULL\n  THEN 'Girmedi'\n  ELSE 'Girdi' END FROM sinav;").fetchall())
print("YORUM ELSE'siz (A=NULL dogru):", c.execute("SELECT CASE puan WHEN NULL\nTHEN 'Girmedi' END\nFROM sinav WHERE ad = 'Berk';").fetchall())
print("ANKET SELECT CASE WHEN NULL THEN 'E' ELSE 'H' END:", c.execute("SELECT CASE WHEN NULL THEN 'E' ELSE 'H' END;").fetchall())
