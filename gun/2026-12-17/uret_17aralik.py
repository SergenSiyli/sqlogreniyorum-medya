"""17 Aralık 2026 18:00 Gün 24/30 Alt sorgu (v5 koyu kod editörü + v6 "30 Günde SQL").
İlişkili alt sorguda takma adsız WHERE kategori = kategori → iç sorgu kendi satırını kendisiyle kıyaslar (hep doğru),
MAX tüm tablodan 42000 → yalnız Laptop Air (3 kategoriden 2'si kayboldu); doğrusu FROM urun u ... kategori = u.kategori → 3 satır.
11 Aralık kuralı: 16 sn (kanca 3,5 · NEDEN 2,5 · kopya kartı 5,5 · A/B 4,5). 13 Aralık A/B şeridi, 15 Aralık kayıp-sonuç kancası.
A/B: doğrusunda MAX yerine MIN → A) 3 satır (doğru) / B) 1 satır. Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-17/"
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
    a = "Doğrusunda MAX yerine MIN yazsam?"
    b = "A) 3 satır · B) 1 satır → yoruma harf"
    d.text((540 - d.textlength(a, font=f1) / 2, 1414), a, font=f1, fill=MUTED)
    d.text((540 - d.textlength(b, font=f2) / 2, 1474), b, font=f2, fill=TEXT)


HOOK = [("Her kategorinin", TEXT), ("en pahalısını aradım.", TEXT), ("2'si kayboldu.", PINK)]
print("fit_size ALT SORGU:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT ad FROM urun", "WHERE fiyat = (", "  SELECT MAX(fiyat) FROM urun", "  WHERE kategori = kategori);"]
QB = ["SELECT ad FROM urun u", "WHERE fiyat = (", "  SELECT MAX(fiyat) FROM urun", "  WHERE kategori = u.kategori);"]


def h_hook(d, t):
    pill(d, (70, 230), "GÜN 24/30 · ALT SORGU", fill=CARD2, fg=MUTED, size=36)
    y = hook_title(d, HOOK, 340, 92)
    y0 = y + 34
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="rapor.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + 3 * lh + CS + 10
    x1 = 40 + 34 + d.textlength("  WHERE ", font=fm)
    x2 = x1 + d.textlength("kategori = kategori", font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = x2 + 6
        d.rectangle([xe, ly - CS - 4, xe + 5, ly], fill=TEXT)
    y = sallanan_sonuc(d, t, y + 34, "Sadece Laptop Air", size=60)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 40 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    d.text((40, 330), "urun tablosu (3 kategori):", font=font("Bold", 40), fill=MUTED)
    y1 = table(d, (40, 390), ["ad", "kategori", "fiyat"],
               [("Telefon X", "Telefon", 30000), ("Telefon Mini", "Telefon", 18000),
                ("Kulaklık Pro", "Kulaklık", 4500), ("Kulaklık Lite", "Kulaklık", 1200),
                ("Laptop Air", "Laptop", 42000), ("Laptop 15", "Laptop", 35000)],
               [400, 330, 270], size=38)
    y = R.caption(d, t, "kategori = kategori [hep] [doğru]", y1 + 30, start=0.2, size=58, hl=YELLOW, weight="Black")
    R.caption(d, t, "MAX tüm tablodan: [42000]", y + 12, start=0.2, size=58, hl=PINK, weight="Black")


def h_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=CS, w=1000, title="rapor.sql")
    if R.visible(t, 0.4):
        yy = y + 26 + R.rise(t, 0.4, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 110], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 30), "Telefon X · Kulaklık Pro · Laptop Air", font=mono(38, True), fill=GREEN)
    y = y + 26 + 110
    if R.visible(t, 1.0):
        yy = y + 26 + R.rise(t, 1.0, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: Dış tabloya", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 106), "takma ad ver: u.kategori", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 190), "Adsız sütun iç tabloyu gösterir.", font=font("Black", 48), fill=TEXT)


def h_ab(d, t):
    y2 = 250
    d.text((70, y2), "MAX yerine MIN yazsam?", font=font("Black", 62), fill=TEXT)
    code_box(d, (40, y2 + 100), ["SELECT ad FROM urun u", "WHERE fiyat = (", "  SELECT MIN(fiyat) FROM urun",
                                 "  WHERE kategori = u.kategori);"], size=42, w=1000, title="rapor.sql")
    yb = y2 + 540
    for i, (h, v) in enumerate([("A)", "3 satır"), ("B)", "1 satır")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 150], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 34), h + " " + v, font=font("Black", 62), fill=TEXT)
    pill(d, (70, yb + 180), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=50)


def h_ab_son(d, t):
    h_ab(d, t)
    d.text((70, 1150 + 120), "Her bölüm tek başına · profil · TAKİP ET", font=font("ExtraBold", 40), fill=MUTED)
    d.text((70, 1150 + 180), "Yarın Gün 25: ROW_NUMBER", font=font("Bold", 36), fill=MUTED)


print(reel("reel_30gun_sql_gun24_altsorgu", zincir([(3.5, h_hook), (2.5, h_neden), (5.5, h_kart), (4.5, h_ab_son)]),
           D, seed=124))
