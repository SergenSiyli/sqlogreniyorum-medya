"""30 Kasım 2026 18:00 Reels (v5 koyu kod editörü + v6 "30 Günde SQL"): Gün 7/30 IN — tırnak hatası → 0 satır.
28 Kasım sabah kuralı: kanca 'İstanbul ve Ankara'yı istedim, 0 satır geldi'. Doğrulama: sql_dogrula.py (çıktı sql_dogrula_cikti.txt).
26 Kasım kuralı: ÇÖZÜM EN SONDA (DOĞRUSU ≥10. sn, KURAL kartı yok, gönder + 'Yarın Gün 8' son 2 sn), süre 14-17 sn."""
import sys
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel

D = "/home/claude/sqlogreniyorum-medya/gun/2026-11-30/"
QA = ["SELECT ad, sehir FROM musteri", "WHERE sehir IN", "  ('İstanbul, Ankara');"]
QB = ["SELECT ad, sehir FROM musteri", "WHERE sehir IN", "  ('İstanbul', 'Ankara');"]
TABLO = [("Ayşe", "İstanbul"), ("Can", "Ankara"), ("Ece", "İzmir"), ("Mert", "İstanbul"), ("Deniz", "Bursa")]
RIGHT = [("Ayşe", "İstanbul"), ("Can", "Ankara"), ("Mert", "İstanbul")]


def s_hook(d, t):
    pill(d, (70, 260), "30 GÜNDE SQL · GÜN 7/30", fill=YELLOW, size=44)
    y = hook_title(d, [("İstanbul ve Ankara'yı", TEXT), ("istedim.", TEXT), ("0 satır geldi.", PINK)], 370, 92)
    y = code_box(d, (40, y + 36), QA, size=52, w=1000, title="musteri.sql")
    d.rounded_rectangle([40, y + 36, 1040, y + 190], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80, y + 68), "Sonuç: 0 satır", font=mono(60, True), fill=RED)
    text_block(d, (70, y + 240), "Neden?", font("Black", 96), fill=TEXT, max_w=940)


def s_neden(d, t):
    pill(d, (70, 260), "NEDEN?", fill=RED, size=46)
    y = table(d, (40, 370), ["ad", "sehir"], TABLO, [440, 560], size=52, hl_rows=[0, 1, 3])
    y = R.caption(d, t, "İki şehir, [tek] tırnakta.", y + 40, start=0.4, size=66, hl=YELLOW, weight="ExtraBold")
    if R.visible(t, 2.0):
        yy = y + 30 + R.rise(t, 2.0, 30)
        d.text((70, yy), "SQL'in okuduğu:", font=font("Bold", 48), fill=MUTED)
        y = code_box(d, (40, yy + 70), ["WHERE sehir =", "  'İstanbul, Ankara'"], size=52, w=1000)
    R.caption(d, t, "Böyle bir şehir [yok] → 0 satır.", y + 30, start=4.0, size=56, hl=PINK, weight="Bold")


def s_dogru(d, t):
    pill(d, (70, 260), "DOĞRUSU", fill=GREEN, size=46)
    y = code_box(d, (40, 370), QB, size=52, w=1000, title="musteri.sql")
    if R.visible(t, 0.6):
        yy = y + 36 + R.rise(t, 0.6, 40)
        y2 = table(d, (40, yy), ["ad", "sehir"], RIGHT, [440, 560], size=50)
        R.caption(d, t, "Her değere [ayrı] tırnak.", y2 + 26, start=1.4, size=56, hl=YELLOW, weight="ExtraBold")
    if R.visible(t, 4.0):
        yy = 1300 + R.rise(t, 4.0, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 190], radius=26, fill=CARD, outline=TEAL, width=3)
        d.text((80, yy + 25), "30 günü tek başına yapma:", font=font("ExtraBold", 54), fill=TEXT)
        d.text((80, yy + 105), "1 kişiye gönder →", font=font("Black", 58), fill=TEAL)
        pill(d, (70, yy + 220), "Yarın Gün 8/30: LIKE", fill=YELLOW, size=50)


sc = [(3.2, s_hook), (6.8, s_neden), (6.0, s_dogru)]
print(reel("reel_30gun_sql_gun07_in", sc, D, seed=97))
