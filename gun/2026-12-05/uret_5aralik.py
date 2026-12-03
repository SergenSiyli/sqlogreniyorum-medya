"""5 Aralık 2026 18:00 Reels (v5 koyu kod editörü + v6 "30 Günde SQL"): Gün 12/30 SUM — SUM('tutar') tırnak hatası → 0.0.
2 Aralık: kanca 3 kısa satır punto ≥88; 21:50 yavaş tempo (4,6/9,8/8,8). 3 Aralık sabah kuralı: 2,5. sn'den sonuna kadar
sabit takip şeridi (y≈1560-1660, punto ≥44). 1 Aralık: tek karakter hatası → 0. 30 Kasım: seri etiketi sonda. 26 Kasım: çözüm en sonda.
Doğrulama: sql_dogrula.py (çıktı sql_dogrula_cikti.txt)."""
import sys
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-05/"
HOOK = [("Günün cirosunu", TEXT), ("topladım.", TEXT), ("0 geldi.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT SUM('tutar')", "FROM satis;"]
QB = ["SELECT SUM(tutar)", "FROM satis;"]
TABLO = [("Ayşe", "1200"), ("Can", "850"), ("Ece", "600"), ("Mert", "950")]
SERIT_T = 2.5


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
    y = code_box(d, (40, y + 40), QA, size=54, w=1000, title="satis.sql")
    d.rounded_rectangle([40, y + 40, 1040, y + 194], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80, y + 72), "Sonuç: 0.0", font=mono(64, True), fill=RED)
    text_block(d, (70, y + 240), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def s_neden(d, t):
    pill(d, (70, 260), "NEDEN?", fill=RED, size=46)
    y = table(d, (40, 370), ["kasiyer", "tutar"], TABLO, [500, 500], size=52)
    y = R.caption(d, t, "'tutar' tek tırnakta = [metin], sütun değil.", y + 40, start=0.4, size=60, hl=YELLOW, weight="ExtraBold")
    y = R.caption(d, t, "Metin sayıya çevrilince [0] olur.", y + 30, start=3.0, size=58, hl=PINK, weight="Bold")
    R.caption(d, t, "4 satır × 0 → toplam [0].", y + 30, start=5.0, size=58, hl=PINK, weight="Bold")


def s_dogru(d, t):
    pill(d, (70, 260), "DOĞRUSU", fill=GREEN, size=46)
    y = code_box(d, (40, 370), QB, size=54, w=1000, title="satis.sql")
    if R.visible(t, 0.6):
        yy = y + 36 + R.rise(t, 0.6, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 154], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 32), "Sonuç: 3600", font=mono(64, True), fill=GREEN)
        R.caption(d, t, "Sütun adı [tırnaksız] yazılır.", yy + 190, start=1.4, size=60, hl=YELLOW, weight="ExtraBold")
    if R.visible(t, 4.0):
        yy = 1130 + R.rise(t, 4.0, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 190], radius=26, fill=CARD, outline=TEAL, width=3)
        d.text((80, yy + 25), "30 Günde SQL · Gün 12/30", font=font("ExtraBold", 54), fill=TEXT)
        d.text((80, yy + 105), "Takip et, yarın Gün 13", font=font("Black", 58), fill=TEAL)
        pill(d, (70, yy + 215), "1 kişiye gönder →", fill=YELLOW, size=50)


def seritli(fn, ofs):
    def g(d, t):
        fn(d, t)
        if ofs + t >= SERIT_T:
            serit(d)
    return g


sc = [(4.6, s_hook), (9.8, s_neden), (8.8, s_dogru)]
acc, sc2 = 0.0, []
for dur, fn in sc:
    sc2.append((dur, seritli(fn, acc)))
    acc += dur
print(reel("reel_30gun_sql_gun12_sum", sc2, D, seed=112))
