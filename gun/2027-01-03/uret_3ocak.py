"""3 Ocak 2027 (Pazar) 18:00 30 SQL HATASI · 11/30 'Kalemi 40 TL'ye ekledim, kasada 12 TL çıktı'.
1 Ocak TEK DEĞİŞİKLİK: ilk kare (a) tam 2 satırlık komut 'INSERT INTO urun' / 'VALUES ('Kalem', 40, 12);' + sarı alt çizgi + kırmızı '→ fiyat: 12 TL'.
31 Aralık KAYDET kartı (etiket ve A/B yok). Tempo 4,6 / 9,8 / 8,8 / 3,0 = 26,2 sn.
urun(ad, stok, fiyat): sütunsuz INSERT → stok 40, fiyat 12; doğrusu (ad, fiyat, stok) → fiyat 40, stok 12. Doğrulama: sql_dogrula_cikti.txt."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2027-01-03/"
SERIT_T = 2.5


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


def sigdir(d, s, w, size, weight="Black"):
    while d.textlength(s, font=font(weight, size)) > w and size > 40:
        size -= 2
    return size



HOOK = [("Kalemi 40 TL'ye", TEXT), ("ekledim, kasada", TEXT), ("12 TL çıktı.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QH = ["INSERT INTO urun", "VALUES ('Kalem', 40, 12);"]
SERI = "30 SQL HATASI · 11/30"
CS = 54


def h_hook(d, t):
    pill(d, (70, 240), SERI, fill=YELLOW, size=44)
    y = hook_title(d, HOOK, 370, 92)
    top = y + 40
    yc = code_box(d, (40, top), QH, size=CS, w=1000, title="kalem.sql")
    fm = mono(CS)
    ly = top + 34 + 56 + int(CS * 1.5) + CS + 6
    x1 = 40 + 34 + d.textlength("VALUES ('Kalem', ", font=fm)
    x2 = 40 + 34 + d.textlength("VALUES ('Kalem', 40, 12)", font=fm)
    assert x2 < 1030, ("kod taşıyor", x2)
    d.rectangle([x1 - 6, ly, x2 + 6, ly + 8], fill=YELLOW)
    d.text((x1 - 20, ly + 12), "hangi sütun?", font=font("Black", 32), fill=YELLOW)
    y0 = yc + 54
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    s = "→ fiyat: 12 TL"
    fs = sigdir(d, s, 900, 104)
    d.rounded_rectangle([40 + dx, y0, 1040 + dx, y0 + 170], radius=26, fill=CARD, outline=RED, width=4)
    d.text((80 + dx, y0 + 22), s, font=font("Black", fs), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y0 + 200 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 96), fill=TEXT, max_w=940)
    assert y0 + 200 + 120 < 1560, ("hook taşıyor", y0)


ROWS = [("Defter", "25", "60", False), ("Silgi", "80", "15", False), ("Cetvel", "30", "35", False), ("Kalem", "40", "12", True)]


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    y = R.caption(d, t, "Sütun adı yazmazsan değerler [tablonun sırasıyla] yerleşir:", 330,
                  start=0.2, size=50, hl=PINK, weight="ExtraBold")
    yy = y + 30
    cols = [(70, "ad"), (430, "stok"), (730, "fiyat")]
    if R.visible(t, 1.6):
        for x, c in cols:
            d.text((x, yy), c, font=font("Bold", 40), fill=MUTED)
        yy += 60
        for i, (ad, st, fi, yeni) in enumerate(ROWS):
            if not R.visible(t, 1.9 + i * 0.5):
                break
            cy = yy + i * 86
            col = RED if yeni else CARD2
            d.rounded_rectangle([40, cy, 1040, cy + 74], radius=16, fill=CARD2, outline=col, width=3 if yeni else 1)
            d.text((70, cy + 12), ad, font=font("Bold", 44), fill=TEXT)
            d.text((430, cy + 12), st, font=font("Black", 44), fill=RED if yeni else MUTED)
            d.text((730, cy + 12), fi + " TL", font=font("Black", 44), fill=RED if yeni else MUTED)
        yy += 4 * 86
    if R.visible(t, 4.6):
        d.text((60, yy + 24), "40 stoğa, 12 fiyata gitti.", font=font("Black", 54), fill=RED)
        d.text((60, yy + 100), "SQL hata vermedi.", font=font("Black", 54), fill=TEXT)
    if R.visible(t, 6.4):
        d.text((60, yy + 176), "Kalem 12 TL'den satıldı.", font=font("Black", 54), fill=PINK)
        assert yy + 250 < 1560, ("neden taşıyor", yy)


Q1 = ["SELECT * FROM urun LIMIT 1;"]
Q2 = ["INSERT INTO urun (ad, fiyat, stok)", "VALUES ('Kalem', 40, 12);"]


def h_dogru(d, t):
    pill(d, (70, 230), "DOĞRUSU", fill=GREEN, size=50)
    d.text((70, 330), "1) Sütun sırasına bak", font=font("Black", 48), fill=TEXT)
    y = code_box(d, (40, 400), Q1, size=44, w=1000, title="once_bak.sql")
    if R.visible(t, 1.0):
        yy = y + 18 + R.rise(t, 1.0, 30)
        d.text((70, yy), "→ ad | stok | fiyat", font=font("Black", 58), fill=GREEN)
    y = y + 18 + 90
    if R.visible(t, 3.0):
        yy = y + R.rise(t, 3.0, 40)
        d.text((70, yy), "2) INSERT'te sütunları yaz", font=font("Black", 48), fill=TEXT)
        fm = mono(42)
        assert 40 + 34 + d.textlength(Q2[0], font=fm) < 1030, "Q2 taşıyor"
        y2 = code_box(d, (40, yy + 70), Q2, size=42, w=1000, title="kalem.sql")
        if R.visible(t, 4.2):
            d.text((70, y2 + 18), "→ fiyat: 40 TL · stok: 12", font=font("Black", 58), fill=GREEN)
        assert y2 + 18 + 80 < 1560, ("doğrusu taşıyor", y2)


def yer_imi(d, x, y, w=70, h=96, col=YELLOW):
    d.polygon([(x, y), (x + w, y), (x + w, y + h), (x + w / 2, y + h - 26), (x, y + h)], fill=col)


def h_son(d, t):
    yy = 230
    d.rounded_rectangle([40, yy, 1040, yy + 560], radius=30, fill=CARD, outline=YELLOW, width=4)
    yer_imi(d, 90, yy + 46)
    d.text((190, yy + 30), "KAYDET", font=font("Black", 110), fill=YELLOW)
    for i, s in enumerate(["INSERT'te sütun", "adlarını her zaman", "yaz."]):
        d.text((90, yy + 200 + i * 104), s, font=font("Black", 64), fill=TEXT if i < 2 else TEAL)
    y2 = yy + 600
    d.rounded_rectangle([40, y2, 1040, y2 + 360], radius=26, fill=CARD2, outline=PINK, width=3)
    d.text((80, y2 + 24), "Yarın 12/30:", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, y2 + 96), "Bir Ayşe'yi kapattım,", font=font("Black", 52), fill=PINK)
    d.text((80, y2 + 160), "3 Ayşe birden gitti", font=font("Black", 52), fill=PINK)
    d.rounded_rectangle([80, y2 + 250, 400, y2 + 330], radius=40, fill=PINK)
    d.text((112, y2 + 262), "+ Takip et", font=font("Black", 46), fill=BG)
    assert y2 + 360 < 1560, ("son kart taşıyor", y2)


print(reel("reel_30_sql_hatasi_11_kalem_12_tl",
           zincir([(4.6, h_hook), (9.8, h_neden), (8.8, h_dogru), (3.0, h_son)]), D, seed=271))
