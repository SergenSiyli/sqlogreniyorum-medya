"""18 Aralık 2026 18:00 Gün 25/30 ROW_NUMBER (v5 koyu kod editörü + v6 "30 Günde SQL").
PARTITION BY unutulunca ROW_NUMBER tüm tabloyu tek grup sayar → rn = 1 yalnız en son sipariş (Deniz 600): 4 müşteriden 3'ü kayboldu.
Doğrusu PARTITION BY musteri → Ali 450, Can 150, Deniz 600, Ece 520. 16 Aralık kuralı: iş/para senaryosu (sipariş).
11 Aralık kuralı: 16 sn (kanca 3,5 · NEDEN 2,5 · kopya kartı 5,5 · A/B 4,5). 13 Aralık A/B şeridi, 15 Aralık kayıp-sonuç kancası.
A/B: doğrusunda rn <= 2 → A) 8 satır / B) 7 satır (doğru, Can'ın tek siparişi var). Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-18/"
SERIT_T = 2.5
AB_T = 3.5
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
        if ofs + t >= AB_T:
            ab_serit(d)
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





def ab_serit(d):
    d.rounded_rectangle([40, 1400, 1040, 1545], radius=26, fill=CARD, outline=PINK, width=3)
    f1, f2 = font("ExtraBold", 46), font("Black", 50)
    a = "Doğrusunda rn <= 2 yazsam?"
    b = "A) 8 satır · B) 7 satır → yoruma harf"
    d.text((540 - d.textlength(a, font=f1) / 2, 1414), a, font=f1, fill=MUTED)
    d.text((540 - d.textlength(b, font=f2) / 2, 1474), b, font=f2, fill=TEXT)


HOOK = [("Her müşterinin", TEXT), ("son siparişini aldım.", TEXT), ("3 müşteri kayboldu.", PINK)]
print("fit_size ROW_NUMBER:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT musteri, tutar FROM (", "  SELECT *, ROW_NUMBER() OVER (", "    ORDER BY tarih DESC) AS rn", "  FROM siparis) WHERE rn = 1;"]
QB = ["SELECT musteri, tutar FROM (", "  SELECT *, ROW_NUMBER() OVER (", "    PARTITION BY musteri", "    ORDER BY tarih DESC) AS rn", "  FROM siparis) WHERE rn = 1;"]
QC = QB[:4] + ["  FROM siparis) WHERE rn <= 2;"]


def h_hook(d, t):
    pill(d, (70, 230), "GÜN 25/30 · ROW_NUMBER", fill=CARD2, fg=MUTED, size=36)
    y = hook_title(d, HOOK, 340, 92)
    y0 = y + 34
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="rapor.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + 2 * lh + CS + 10
    x1 = 40 + 34 + d.textlength("    ", font=fm)
    x2 = x1 + d.textlength("ORDER BY tarih DESC)", font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = x1 - 10
        d.rectangle([xe, ly - CS - 4, xe + 5, ly], fill=TEXT)
    y = sallanan_sonuc(d, t, y + 34, "Sadece Deniz · 600", size=60)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 40 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    d.text((40, 330), "siparis tablosu (4 müşteri):", font=font("Bold", 40), fill=MUTED)
    y1 = table(d, (40, 390), ["musteri", "tarih", "tutar"],
               [("Ali", "2026-12-01", 300), ("Ali", "2026-12-10", 450), ("Ece", "2026-12-05", 200),
                ("Ece", "2026-12-14", 520), ("Can", "2026-12-08", 150), ("Deniz", "2026-12-02", 380),
                ("Deniz", "2026-12-15", 600)],
               [300, 430, 270], size=38)
    y = R.caption(d, t, "PARTITION BY yok → [tek] [grup]", y1 + 30, start=0.2, size=58, hl=YELLOW, weight="Black")
    R.caption(d, t, "rn = 1 sadece [en son] [sipariş]", y + 12, start=0.2, size=58, hl=PINK, weight="Black")


def h_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=CS, w=1000, title="rapor.sql")
    if R.visible(t, 0.4):
        yy = y + 26 + R.rise(t, 0.4, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 110], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 30), "Ali 450 · Can 150 · Deniz 600 · Ece 520", font=mono(34, True), fill=GREEN)
    y = y + 26 + 110
    if R.visible(t, 1.0):
        yy = y + 26 + R.rise(t, 1.0, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: Müşteri başına", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 106), "sıra için PARTITION BY.", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 190), "Yoksa tüm tablo tek grup olur.", font=font("Black", 48), fill=TEXT)


def h_ab(d, t):
    y2 = 250
    d.text((70, y2), "rn <= 2 yazsam kaç satır?", font=font("Black", 60), fill=TEXT)
    code_box(d, (40, y2 + 100), QC, size=42, w=1000, title="rapor.sql")
    yb = y2 + 610
    for i, (h, v) in enumerate([("A)", "8 satır"), ("B)", "7 satır")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 150], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 34), h + " " + v, font=font("Black", 62), fill=TEXT)
    pill(d, (70, yb + 180), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=50)


def h_ab_son(d, t):
    h_ab(d, t)
    d.text((70, 1150 + 120), "Her bölüm tek başına · profil · TAKİP ET", font=font("ExtraBold", 40), fill=MUTED)
    d.text((70, 1150 + 180), "Yarın Gün 26: DENSE_RANK", font=font("Bold", 36), fill=MUTED)


print(reel("reel_30gun_sql_gun25_rownumber", zincir([(3.5, h_hook), (2.5, h_neden), (5.5, h_kart), (4.5, h_ab_son)]),
           D, seed=125))
