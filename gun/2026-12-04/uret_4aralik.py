"""4 Aralık 2026 18:00 Reels (v5 koyu kod editörü + v6 "30 Günde SQL"): Gün 11/30 COUNT — COUNT(kargo) NULL'ları saymaz → 0.
2 Aralık sabah kuralı: kanca başlığı 3 kısa satır, punto ≥88. 1 Aralık: tek kelime hatası → 0. 30 Kasım: seri etiketi sonda.
29 Kasım: ilk kare ≤15 kelime. 26 Kasım: çözüm en sonda. Doğrulama: sql_dogrula.py (çıktı sql_dogrula_cikti.txt)."""
import sys
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-04/"
HOOK = [("Kargolanmayan", TEXT), ("siparişleri saydım.", TEXT), ("0 geldi.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT COUNT(kargo) FROM siparis", "WHERE kargo IS NULL;"]
QB = ["SELECT COUNT(*) FROM siparis", "WHERE kargo IS NULL;"]
TABLO = [("101", "TR123"), ("102", "NULL"), ("103", "TR456"), ("104", "NULL"), ("105", "TR789")]


def s_hook(d, t):
    y = hook_title(d, HOOK, 370, 92)
    y = code_box(d, (40, y + 40), QA, size=46, w=1000, title="siparis.sql")
    d.rounded_rectangle([40, y + 40, 1040, y + 194], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80, y + 72), "Sonuç: 0", font=mono(64, True), fill=RED)
    text_block(d, (70, y + 250), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def s_neden(d, t):
    pill(d, (70, 260), "NEDEN?", fill=RED, size=46)
    y = table(d, (40, 370), ["no", "kargo"], TABLO, [440, 560], size=52, hl_rows=[1, 3])
    y = R.caption(d, t, "COUNT(kargo), kargo [NULL] olanı saymaz.", y + 40, start=0.4, size=60, hl=YELLOW, weight="ExtraBold")
    R.caption(d, t, "WHERE sonrası kalan 2 satırın ikisi de NULL → [0].", y + 30, start=3.0, size=56, hl=PINK, weight="Bold")


def s_dogru(d, t):
    pill(d, (70, 260), "DOĞRUSU", fill=GREEN, size=46)
    y = code_box(d, (40, 370), QB, size=48, w=1000, title="siparis.sql")
    if R.visible(t, 0.6):
        yy = y + 36 + R.rise(t, 0.6, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 154], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 32), "Sonuç: 2", font=mono(64, True), fill=GREEN)
        R.caption(d, t, "COUNT(*) [satırı] sayar, değeri değil.", yy + 190, start=1.4, size=60, hl=YELLOW, weight="ExtraBold")
    if R.visible(t, 4.0):
        yy = 1290 + R.rise(t, 4.0, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 190], radius=26, fill=CARD, outline=TEAL, width=3)
        d.text((80, yy + 25), "30 Günde SQL · Gün 11/30", font=font("ExtraBold", 54), fill=TEXT)
        d.text((80, yy + 105), "Takip et, yarın Gün 12", font=font("Black", 58), fill=TEAL)
        pill(d, (70, yy + 220), "1 kişiye gönder →", fill=YELLOW, size=50)


sc = [(4.6, s_hook), (9.8, s_neden), (8.8, s_dogru)]  # 2 Aralık: okunabilirlik, yavaşlatıldı (izleyici yorumu)
print(reel("reel_30gun_sql_gun11_count", sc, D, seed=103))
