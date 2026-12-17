"""19 Aralık 2026 18:00 Gün 26/30 DENSE_RANK (v5 koyu kod editörü + v6 "30 Günde SQL").
RANK eşitlikte numara atlar (1,1,3,3,5) → WHERE sira <= 2 yalnız Ali, Ece: 750 cirolu Can ve Deniz (2. sıra) kayboldu.
Doğrusu DENSE_RANK (1,1,2,2,3) → Ali, Ece, Can, Deniz. 16 Aralık kuralı: iş/para (ciro/prim). 15 Aralık kayıp-sonuç kancası.
11 Aralık kuralı: 16 sn (kanca 3,5 · NEDEN 2,5 · kopya kartı 5,5 · A/B 4,5). 17 Aralık kuralı: A/B şeridi YOK, A/B yalnız son kartta.
A/B: doğrusunda sira = 3 → A) Mert (doğru) / B) Can, Deniz (RANK tuzağı). Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-19/"
SERIT_T = 2.5
CS = 46


def serit(d):
    d.rounded_rectangle([40, 1560, 1040, 1660], radius=30, fill=TEXT)
    f1, f2 = font("ExtraBold", 44), font("Black", 46)
    a, b = "Her gün 1 SQL hatası · 18:00 · ", "TAKİP ET"
    wa, wb = d.textlength(a, font=f1), d.textlength(b, font=f2)
    x = 540 - (wa + wb) / 2
    d.text((x, 1584), a, font=f1, fill=BG)
    d.text((x + wa, 1582), b, font=f2, fill=PINK)


def seritli(fn, ofs):
    def g(d, t):
        fn(d, t)
        if ofs + t >= SERIT_T:
            serit(d)
    return g


def zincir(sc):
    acc, out = 0.0, []
    for dur, fn in sc:
        out.append((dur, seritli(fn, acc)))
        acc += dur
    return out


def sallanan_sonuc(d, t, y, metin, renk=RED, t0=0.9, size=64):
    dx = int(8 * math.sin((t - t0) * 2 * math.pi / 0.1)) if t0 <= t <= t0 + 0.3 else 0
    d.rounded_rectangle([40 + dx, y, 1040 + dx, y + 154], radius=26, fill=CARD, outline=renk, width=3)
    d.text((80 + dx, y + 32), metin, font=mono(size, True), fill=renk)
    return y + 154





HOOK = [("Ciroda ilk 2 sıraya", TEXT), ("prim listesi çektim.", TEXT), ("2 kişi kayboldu.", PINK)]
print("fit_size DENSE_RANK:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT ad, ciro FROM (", "  SELECT *, RANK() OVER (", "    ORDER BY ciro DESC) AS sira", "  FROM satis) WHERE sira <= 2;"]
QB = ["SELECT ad, ciro FROM (", "  SELECT *, DENSE_RANK() OVER (", "    ORDER BY ciro DESC) AS sira", "  FROM satis) WHERE sira <= 2;"]
QC = QB[:3] + ["  FROM satis) WHERE sira = 3;"]


def h_hook(d, t):
    pill(d, (70, 230), "GÜN 26/30 · DENSE_RANK", fill=CARD2, fg=MUTED, size=36)
    y = hook_title(d, HOOK, 340, 92)
    y0 = y + 34
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="prim.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + 1 * lh + CS + 10
    x1 = 40 + 34 + d.textlength("  SELECT *, ", font=fm)
    x2 = x1 + d.textlength("RANK()", font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = x1 - 10
        d.rectangle([xe, ly - CS - 4, xe + 5, ly], fill=TEXT)
    y = sallanan_sonuc(d, t, y + 34, "Sadece Ali · Ece", size=60)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 40 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    d.text((40, 330), "satis tablosu + RANK:", font=font("Bold", 40), fill=MUTED)
    y1 = table(d, (40, 390), ["ad", "ciro", "RANK"],
               [("Ali", 900, 1), ("Ece", 900, 1), ("Can", 750, 3), ("Deniz", 750, 3), ("Mert", 500, 5)],
               [360, 320, 320], size=44)
    y = R.caption(d, t, "RANK eşitlikte [2'yi] [atlar]", y1 + 40, start=0.2, size=60, hl=YELLOW, weight="Black")
    R.caption(d, t, "750'ler [3.] [sıra] oldu", y + 12, start=0.2, size=60, hl=PINK, weight="Black")


def h_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=CS, w=1000, title="prim.sql")
    if R.visible(t, 0.4):
        yy = y + 26 + R.rise(t, 0.4, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 110], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 30), "Ali · Ece · Can · Deniz", font=mono(40, True), fill=GREEN)
    y = y + 26 + 110
    if R.visible(t, 1.0):
        yy = y + 26 + R.rise(t, 1.0, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: Sıra atlamasın", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 106), "istiyorsan DENSE_RANK.", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 190), "RANK eşitlikte numara atlar.", font=font("Black", 48), fill=TEXT)


def h_ab(d, t):
    y2 = 250
    d.text((70, y2), "sira = 3 yazsam kim gelir?", font=font("Black", 60), fill=TEXT)
    code_box(d, (40, y2 + 100), QC, size=42, w=1000, title="prim.sql")
    yb = y2 + 560
    for i, (h, v) in enumerate([("A)", "Mert"), ("B)", "Can, Deniz")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 150], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 34), h + " " + v, font=font("Black", 60), fill=TEXT)
    pill(d, (70, yb + 180), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=50)


def h_ab_son(d, t):
    h_ab(d, t)
    d.text((70, 1150 + 120), "Her bölüm tek başına · profil · TAKİP ET", font=font("ExtraBold", 40), fill=MUTED)
    d.text((70, 1150 + 180), "Yarın Gün 27: LAG", font=font("Bold", 36), fill=MUTED)


print(reel("reel_30gun_sql_gun26_denserank", zincir([(3.5, h_hook), (2.5, h_neden), (5.5, h_kart), (4.5, h_ab_son)]),
           D, seed=126))
