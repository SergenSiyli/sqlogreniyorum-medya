"""1 Aralık 2026 18:00 Reels (v5 koyu kod editörü + v6 "30 Günde SQL"): Gün 8/30 LIKE — joker % unutuldu → 0 satır.
29 Kasım sabah kuralı: İLK KARE ≤15 kelime, başlık 2 satır, kod 2 satır, sonuç tek satır, yalnız "Neden?", blok dikeyde ortalı.
26 Kasım kuralı: ÇÖZÜM EN SONDA, gönder + 'Yarın Gün 9' son 2 sn. Doğrulama: sql_dogrula.py (çıktı sql_dogrula_cikti.txt)."""
import sys
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-01/"
QA = ["SELECT ad FROM musteri", "WHERE ad LIKE 'Ah';"]
QB = ["SELECT ad FROM musteri", "WHERE ad LIKE 'Ah%';"]
TABLO = [("Ahmet",), ("Ayşe",), ("Ahu",), ("Mehmet",), ("Can",)]
RIGHT = [("Ahmet",), ("Ahu",)]


def s_hook(d, t):
    pill(d, (70, 430), "30 GÜNDE SQL · GÜN 8/30", fill=YELLOW, size=52)
    y = hook_title(d, [("Ah ile başlayanları istedim.", TEXT), ("0 satır geldi.", PINK)], 570, 104)
    y = code_box(d, (40, y + 50), QA, size=60, w=1000, title="musteri.sql")
    d.rounded_rectangle([40, y + 50, 1040, y + 210], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80, y + 84), "Sonuç: 0 satır", font=mono(66, True), fill=RED)
    text_block(d, (70, y + 270), "Neden?", font("Black", 110), fill=TEXT, max_w=940)


def s_neden(d, t):
    pill(d, (70, 260), "NEDEN?", fill=RED, size=46)
    y = table(d, (40, 370), ["ad"], TABLO, [1000], size=52, hl_rows=[0, 2])
    y = R.caption(d, t, "Joker [yok]: LIKE 'Ah' tam eşleşme arar.", y + 40, start=0.4, size=60, hl=YELLOW, weight="ExtraBold")
    if R.visible(t, 2.0):
        yy = y + 30 + R.rise(t, 2.0, 30)
        d.text((70, yy), "SQL'in okuduğu:", font=font("Bold", 48), fill=MUTED)
        y = code_box(d, (40, yy + 70), ["WHERE ad = 'Ah'"], size=56, w=1000)
    R.caption(d, t, "Adı tam 'Ah' olan [yok] → 0 satır.", y + 30, start=4.0, size=56, hl=PINK, weight="Bold")


def s_dogru(d, t):
    pill(d, (70, 260), "DOĞRUSU", fill=GREEN, size=46)
    y = code_box(d, (40, 370), QB, size=60, w=1000, title="musteri.sql")
    if R.visible(t, 0.6):
        yy = y + 36 + R.rise(t, 0.6, 40)
        y2 = table(d, (40, yy), ["ad"], RIGHT, [1000], size=54)
        R.caption(d, t, "% = '[arkası ne olursa]'", y2 + 30, start=1.4, size=62, hl=YELLOW, weight="ExtraBold")
    if R.visible(t, 4.0):
        yy = 1300 + R.rise(t, 4.0, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 190], radius=26, fill=CARD, outline=TEAL, width=3)
        d.text((80, yy + 25), "30 günü tek başına yapma:", font=font("ExtraBold", 54), fill=TEXT)
        d.text((80, yy + 105), "1 kişiye gönder →", font=font("Black", 58), fill=TEAL)
        pill(d, (70, yy + 220), "Yarın Gün 9/30: IS NULL", fill=YELLOW, size=50)


sc = [(3.2, s_hook), (6.8, s_neden), (6.0, s_dogru)]
print(reel("reel_30gun_sql_gun08_like", sc, D, seed=98))
