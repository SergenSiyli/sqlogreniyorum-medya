"""3 Aralık 2026 18:00 Reels (v5 koyu kod editörü + v6 "30 Günde SQL"): Gün 10/30 BETWEEN — sınırlar ters → 0 satır.
1 Aralık sabah kuralı: kanca = tek kelime/karakter hatası → 0 satır. 30 Kasım: seri etiketi sonda. 29 Kasım: ilk kare ≤15 kelime.
26 Kasım: çözüm en sonda. Doğrulama: sql_dogrula.py (çıktı sql_dogrula_cikti.txt)."""
import sys
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-03/"
QA = ["SELECT ad FROM urun", "WHERE fiyat BETWEEN 100 AND 50;"]
QB = ["SELECT ad FROM urun", "WHERE fiyat BETWEEN 50 AND 100;"]
TABLO = [("Kulaklık", "80"), ("Mouse", "50"), ("Klavye", "120"), ("Kablo", "30"), ("Hoparlör", "100")]
RIGHT = [("Kulaklık",), ("Mouse",), ("Hoparlör",)]


def s_hook(d, t):
    y = hook_title(d, [("50-100 TL arası ürünleri", TEXT), ("istedim. 0 satır geldi.", PINK)], 520, 92)
    y = code_box(d, (40, y + 50), QA, size=48, w=1000, title="urun.sql")
    d.rounded_rectangle([40, y + 50, 1040, y + 210], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80, y + 84), "Sonuç: 0 satır", font=mono(66, True), fill=RED)
    text_block(d, (70, y + 270), "Neden?", font("Black", 110), fill=TEXT, max_w=940)


def s_neden(d, t):
    pill(d, (70, 260), "NEDEN?", fill=RED, size=46)
    y = table(d, (40, 370), ["ad", "fiyat"], TABLO, [560, 440], size=52)
    y = R.caption(d, t, "BETWEEN önce [küçüğü], sonra büyüğü ister.", y + 40, start=0.4, size=60, hl=YELLOW, weight="ExtraBold")
    if R.visible(t, 2.0):
        yy = y + 30 + R.rise(t, 2.0, 30)
        d.text((70, yy), "SQL'in okuduğu:", font=font("Bold", 48), fill=MUTED)
        y = code_box(d, (40, yy + 70), ["fiyat >= 100 AND", "fiyat <= 50"], size=56, w=1000)
    R.caption(d, t, "Hem 100 ve üstü hem 50 ve altı olan sayı yok → [0 satır].", y + 30, start=4.0, size=54, hl=PINK, weight="Bold")


def s_dogru(d, t):
    pill(d, (70, 260), "DOĞRUSU", fill=GREEN, size=46)
    y = code_box(d, (40, 370), QB, size=48, w=1000, title="urun.sql")
    if R.visible(t, 0.6):
        yy = y + 36 + R.rise(t, 0.6, 40)
        y2 = table(d, (40, yy), ["ad"], RIGHT, [1000], size=54)
        R.caption(d, t, "Küçük sayı [önce]. 50 ve 100 de dahil.", y2 + 30, start=1.4, size=62, hl=YELLOW, weight="ExtraBold")
    if R.visible(t, 4.0):
        yy = 1290 + R.rise(t, 4.0, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 190], radius=26, fill=CARD, outline=TEAL, width=3)
        d.text((80, yy + 25), "30 Günde SQL · Gün 10/30", font=font("ExtraBold", 54), fill=TEXT)
        d.text((80, yy + 105), "Takip et, yarın Gün 11", font=font("Black", 58), fill=TEAL)
        pill(d, (70, yy + 220), "1 kişiye gönder →", fill=YELLOW, size=50)


sc = [(4.6, s_hook), (9.8, s_neden), (8.8, s_dogru)]  # 2 Aralık: okunabilirlik, yavaşlatıldı (izleyici yorumu)
print(reel("reel_30gun_sql_gun10_between", sc, D, seed=101))
