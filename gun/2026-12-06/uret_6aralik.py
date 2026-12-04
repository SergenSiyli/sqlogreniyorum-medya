"""6 Aralık 2026 18:00 Reels (v5 koyu kod editörü + v6 "30 Günde SQL"): Gün 13/30 AVG — WHERE tarih = '2026-12' → hiç satır yok → AVG NULL.
2 Aralık: kanca 3 kısa satır punto ≥88; 21:50 yavaş tempo (4,6/9,8/8,8). 3 Aralık: 2,5. sn'den sabit takip şeridi.
4 Aralık sabah kuralı: ilk 1,5 sn'de HAREKET. Not: Görev talimatı 'ilk karede kod + kırmızı yanlış sonuç' istediği için
kod ve sonuç t=0'da tam görünür (daktilo yerine): 0,1-0,7 sn sarı vurgu çizgisi hatalı kısmın altından soldan sağa akar,
imleç yanıp söner, sonuç kutusu 0,9-1,2 sn ±8 px sallanır, "Neden?" 1,4. sn'de alttan kayarak gelir.
Doğrulama: sql_dogrula.py (çıktı sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-06/"
HOOK = [("Aralık ortalamasını", TEXT), ("aldım.", TEXT), ("NULL geldi.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT AVG(tutar) FROM satis", "WHERE tarih = '2026-12';"]
QB = ["SELECT AVG(tutar) FROM satis", "WHERE tarih LIKE '2026-12%';"]
TABLO = [("2026-11-29", "400"), ("2026-12-01", "300"), ("2026-12-02", "500"), ("2026-12-03", "700")]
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
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="satis.sql")
    # hatalı kısım: 2. satırdaki "= '2026-12'"
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + lh + CS + 10
    x1 = 40 + 34 + d.textlength("WHERE tarih ", font=fm)
    x2 = 40 + 34 + d.textlength("WHERE tarih = '2026-12'", font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:  # yanıp sönen imleç
        xe = 40 + 34 + d.textlength(QA[1], font=fm) + 6
        d.rectangle([xe, ly - CS - 4, xe + 5, ly], fill=TEXT)
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y + 40, 1040 + dx, y + 194], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80 + dx, y + 72), "Sonuç: NULL", font=mono(64, True), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 240 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def s_neden(d, t):
    pill(d, (70, 260), "NEDEN?", fill=RED, size=46)
    y = table(d, (40, 370), ["tarih", "tutar"], TABLO, [560, 440], size=50)
    y = R.caption(d, t, "= tam eşitlik ister. Hiçbir tarih tam [‘2026-12’] değil.", y + 40, start=0.4, size=56, hl=YELLOW, weight="ExtraBold")
    y = R.caption(d, t, "Eşleşen satır: [0].", y + 30, start=3.2, size=58, hl=PINK, weight="Bold")
    R.caption(d, t, "Satır yoksa AVG 0 değil, [NULL] döner.", y + 30, start=5.2, size=58, hl=PINK, weight="Bold")


def s_dogru(d, t):
    pill(d, (70, 260), "DOĞRUSU", fill=GREEN, size=46)
    y = code_box(d, (40, 370), QB, size=CS, w=1000, title="satis.sql")
    if R.visible(t, 0.6):
        yy = y + 36 + R.rise(t, 0.6, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 154], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 32), "Sonuç: 500.0", font=mono(64, True), fill=GREEN)
        R.caption(d, t, "Ay filtresi: [LIKE '2026-12%'].", yy + 190, start=1.4, size=58, hl=YELLOW, weight="ExtraBold")
    if R.visible(t, 4.0):
        yy = 1130 + R.rise(t, 4.0, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 190], radius=26, fill=CARD, outline=TEAL, width=3)
        d.text((80, yy + 25), "30 Günde SQL · Gün 13/30", font=font("ExtraBold", 54), fill=TEXT)
        d.text((80, yy + 105), "Takip et, yarın Gün 14", font=font("Black", 58), fill=TEAL)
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
print(reel("reel_30gun_sql_gun13_avg", sc2, D, seed=113))
