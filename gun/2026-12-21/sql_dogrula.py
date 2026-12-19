import sqlite3
c = sqlite3.connect(':memory:')
# 21 Aralık 18:00 Gün 28/30 Tarih: Excel'den gelen GG.AA.YYYY metin tarih, ISO literal ile kıyas → 0 satır
c.executescript('''create table siparis(musteri text, tarih text, tutar int);
insert into siparis values ('Ali','05.11.2026',300),('Ayşe','14.11.2026',450),('Can','03.12.2026',250),
('Ece','09.12.2026',600),('Deniz','15.12.2026',400),('Mert','18.12.2026',350);''')
print('siparis:', c.execute('select * from siparis').fetchall())
print('EKRAN YANLIS:', c.execute("SELECT * FROM siparis\nWHERE tarih >= '2026-12-01';").fetchall())
print('NEDEN 03.12.2026 >= 2026-12-01:', c.execute("SELECT '03.12.2026' >= '2026-12-01';").fetchall())
print('EKRAN DOGRU:', c.execute("""SELECT * FROM siparis
WHERE substr(tarih, 7, 4) || '-' ||
      substr(tarih, 4, 2) || '-' ||
      substr(tarih, 1, 2) >= '2026-12-01';""").fetchall())
print('A/B 2026-01-01 (B 0 satir dogru):', c.execute("SELECT * FROM siparis WHERE tarih >= '2026-01-01';").fetchall())
print('ANKET 03.12.2026 < 15.11.2026:', c.execute("SELECT '03.12.2026' < '15.11.2026';").fetchall())
