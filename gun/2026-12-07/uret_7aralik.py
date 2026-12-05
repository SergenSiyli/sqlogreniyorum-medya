"""7 Aralık 2026 18:00 Reels (v5 koyu kod editörü + v6 "30 Günde SQL"): Gün 14/30 MIN / MAX — WHERE puan = MAX(puan) → HATA.
Kurallar: kanca 3 kısa satır punto ≥88 (2 Aralık) · yavaş tempo (21:50) · 2,5. sn'den takip şeridi (3 Aralık) ·
ilk 1,5 sn hareket (4 Aralık; kod+sonuç t=0'da tam, sarı vurgu çizgisi + imleç + sallanan sonuç + 'Neden?' kayarak) ·
5 Aralık: YORUM TETİĞİ ETİKETLİ (son sahnede soru + pembe 'Cevap + 1 arkadaş etiketle').
Doğrulama: sql_dogrula.py (çıktı sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-07/"
HOOK = [("En yüksek puanı", TEXT), ("alanı aradım.", TEXT), ("Hata geldi.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT ad FROM sinav", "WHERE puan = MAX(puan);"]
QB = ["SELECT ad FROM sinav", "WHERE puan =", " (SELECT MAX(puan) FROM sinav);"]
TABLO = [("Ayşe", "85"), ("Can", "92"), ("Ece", "78"), ("Deniz", "64")]
SERIT_T = 2.5
CS = 50


def serit(d):
    d.rounded_rectangle([40, 1560, 1040, 1660], radius=30, fill=TEXT)
    f1, f2 = font("ExtraBold", 44), font("Black", 46)
    a, b = "Her gün 1 SQL hatası · 18:00 · ", "TAKİP ET"
    wa, wb = d.textlength(a, font=f1), d.textlength(b, font=f2)
    x = 540 - (wa + wb) / 2
    d.text((x, 1584), a, font=f1, fill=BG)
    d.text((x + wa, 1582), b, font=f2, fill=PINK)


def s_hook(d, t):
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="sinav.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + lh + CS + 10
    x1 = 40 + 34 + d.textlength("WHERE puan = ", font=fm)
    x2 = 40 + 34 + d.textlength("WHERE puan = MAX(puan)", font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = 40 + 34 + d.textlength(QA[1], font=fm) + 6
        d.rectangle([xe, ly - CS - 4, xe + 5, ly], fill=TEXT)
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y + 40, 1040 + dx, y + 194], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80 + dx, y + 72), "Sonuç: HATA", font=mono(64, True), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 240 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def s_neden(d, t):
    pill(d, (70, 260), "NEDEN?", fill=RED, size=46)
    y = table(d, (40, 370), ["ad", "puan"], TABLO, [560, 440], size=50)
    y = R.caption(d, t, "WHERE her satıra [tek tek] bakar.", y + 40, start=0.4, size=58, hl=YELLOW, weight="ExtraBold")
    y = R.caption(d, t, "MAX tüm satırları [birlikte] ister.", y + 30, start=3.2, size=58, hl=YELLOW, weight="Bold")
    R.caption(d, t, "Yani WHERE + MAX = [hata].", y + 30, start=5.8, size=58, hl=PINK, weight="Bold")


def s_dogru(d, t):
    pill(d, (70, 260), "DOĞRUSU", fill=GREEN, size=46)
    y = code_box(d, (40, 370), QB, size=46, w=1000, title="sinav.sql")
    if R.visible(t, 0.6):
        yy = y + 30 + R.rise(t, 0.6, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 130], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 24), "Sonuç: Can", font=mono(64, True), fill=GREEN)
        R.caption(d, t, "Önce MAX'ı [alt sorguda] bul.", yy + 155, start=1.4, size=56, hl=YELLOW, weight="ExtraBold")
    if R.visible(t, 4.0):
        yy = 1080 + R.rise(t, 4.0, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 170], radius=26, fill=CARD, outline=TEAL, width=3)
        d.text((80, yy + 20), "30 Günde SQL · Gün 14/30", font=font("ExtraBold", 52), fill=TEXT)
        d.text((80, yy + 92), "Takip et, yarın Gün 15", font=font("Black", 56), fill=TEAL)
    if R.visible(t, 5.4):
        yy = 1280 + R.rise(t, 5.4, 40)
        d.text((70, yy), "En düşük puan kimin?", font=font("ExtraBold", 60), fill=TEXT)
        pill(d, (70, yy + 92), "Cevap + 1 arkadaş etiketle ↓", fill=PINK, size=48)


def seritli(fn, ofs):
    def g(d, t):
        fn(d, t)
        if ofs + t >= SERIT_T:
            serit(d)
    return g


sc = [(4.6, s_hook), (9.8, s_neden), (10.0, s_dogru)]
acc, sc2 = 0.0, []
for dur, fn in sc:
    sc2.append((dur, seritli(fn, acc)))
    acc += dur
print(reel("reel_30gun_sql_gun14_minmax", sc2, D, seed=114))
