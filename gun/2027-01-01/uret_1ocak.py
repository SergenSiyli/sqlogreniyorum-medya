"""1 Ocak 2027 (Cuma) 18:00 30 SQL HATASI · 9/30 'Kargoyu ekledim, ciro düştü'.
29 Aralık ilk kare kuralı (a): tam ve kısa komut, 2 satır, ≤32 karakter; hatalı '+ kargo' sarı alt çizgili; büyük kırmızı sonuç.
Ben-dili kanca (28 Aralık), çerçeve '30 SQL HATASI · 9/30' (27 Aralık), etiketleme çağrısı (26 Aralık), tempo 4,6/9,8/8,8/2,8 = 26,0 sn.
siparis 5 satır; 2 siparişte kargo NULL. SUM(tutar) 3.450; SUM(tutar + kargo) 1.500 (NULL satırlar düşer);
doğrusu SUM(tutar + COALESCE(kargo, 0)) 3.600. Soru: SELECT 900 + NULL → A) 900 / B) NULL → B.
Son kart: Yarın 10/30 (30 Aralık TEK DEĞİŞİKLİK: veri değiştiren komut): WHERE'siz UPDATE, 6 müşteri aynı numara.
Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2027-01-01/"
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



HOOK = [("Kargoyu ekledim,", TEXT), ("ciro 3.450 TL'den", TEXT), ("1.500'e düştü.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QH = ["SELECT SUM(tutar + kargo)", "FROM siparis;"]
ETIKET = ["Ciro raporunu hazırlayan", "iş arkadaşını yorumda etiketle,", "kargo ciroyu yemesin."]
SERI = "30 SQL HATASI · 9/30"


def h_hook(d, t):
    pill(d, (70, 240), SERI, fill=YELLOW, size=44)
    y = hook_title(d, HOOK, 370, 92)
    top = y + 40
    yc = code_box(d, (40, top), QH, size=54, w=1000, title="ciro.sql")
    fm = mono(54)
    ly = top + 34 + 56 + 54 + 4
    x1 = 40 + 34 + d.textlength("SELECT SUM(tutar ", font=fm)
    x2 = 40 + 34 + d.textlength("SELECT SUM(tutar + kargo", font=fm)
    d.rectangle([x1, ly, x2, ly + 8], fill=YELLOW)
    y0 = yc + 30
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y0, 1040 + dx, y0 + 170], radius=26, fill=CARD, outline=RED, width=4)
    d.text((80 + dx, y0 + 22), "→ 1.500 TL", font=font("Black", 110), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y0 + 200 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 96), fill=TEXT, max_w=940)
    assert y0 + 200 + 120 < 1560, ("hook taşıyor", y0)


ROWS = [("400", "50", "450", False), ("900", "NULL", "NULL", True), ("300", "50", "350", False),
        ("1200", "NULL", "NULL", True), ("650", "50", "700", False)]


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    y = R.caption(d, t, "2 siparişte kargo boş (NULL). [NULL'a ne eklersen NULL] olur:", 330,
                  start=0.2, size=48, hl=PINK, weight="ExtraBold")
    yy = y + 30
    if R.visible(t, 1.6):
        d.text((70, yy), "tutar", font=font("Bold", 36), fill=MUTED)
        d.text((330, yy), "+ kargo", font=font("Bold", 36), fill=MUTED)
        d.text((700, yy), "= sonuç", font=font("Bold", 36), fill=MUTED)
        yy += 56
        for i, (a, b, c, bos) in enumerate(ROWS):
            if not R.visible(t, 1.8 + i * 0.5):
                break
            cy = yy + i * 86
            col = RED if bos else MUTED
            d.rounded_rectangle([40, cy, 1040, cy + 74], radius=16, fill=CARD2, outline=col, width=2)
            d.text((70, cy + 14), a, font=font("Bold", 44), fill=TEXT)
            d.text((330, cy + 14), "+ " + b, font=font("Bold", 44), fill=RED if bos else TEXT)
            d.text((700, cy + 12), "= " + c, font=font("Black", 46), fill=col)
        yy += 5 * 86
    if R.visible(t, 5.2):
        d.text((60, yy + 24), "SUM, NULL satırları atlar:", font=font("Black", 54), fill=TEXT)
        d.text((60, yy + 100), "900 + 1.200 TL kayıp", font=font("Black", 60), fill=RED)
        assert yy + 180 < 1560, ("neden taşıyor", yy)


QB = ["SELECT SUM(tutar +", "  COALESCE(kargo, 0))", "FROM siparis;"]


def h_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 340), QB, size=50, w=1000, title="ciro.sql")
    if R.visible(t, 0.6):
        yy = y + 30 + R.rise(t, 0.6, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 180], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 22), "Ciro → 3.600 TL", font=font("Black", 72), fill=GREEN)
        d.text((80, yy + 112), "3.450 ürün + 150 kargo", font=font("Bold", 44), fill=MUTED)
    y = y + 30 + 180
    if R.visible(t, 1.8):
        yy = y + 30 + R.rise(t, 1.8, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 300], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: NULL + sayı = NULL", font=font("Black", 54), fill=TEAL)
        d.text((80, yy + 104), "Toplamadan önce", font=font("Black", 54), fill=TEAL)
        d.text((80, yy + 190), "COALESCE(kargo, 0) yaz", font=font("Black", 54), fill=TEXT)
        assert yy + 300 < 1560, ("kart taşıyor", yy)


QS = ["SELECT 900 + NULL;"]


def h_son(d, t):
    yy = 230
    d.rounded_rectangle([40, yy, 1040, yy + 350], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 24), "Yarın 10/30:", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, yy + 98), "Telefonu düzelttim,", font=font("Black", 52), fill=PINK)
    d.text((80, yy + 162), "6 müşteri aynı numara oldu", font=font("Black", 52), fill=PINK)
    d.rounded_rectangle([80, yy + 240, 400, yy + 320], radius=40, fill=PINK)
    d.text((112, yy + 252), "+ Takip et", font=font("Black", 46), fill=BG)
    d.text((430, yy + 258), "Kopya kartı için kaydet", font=font("Bold", 34), fill=MUTED)
    ye = yy + 380
    d.rounded_rectangle([40, ye, 1040, ye + 230], radius=26, fill=CARD2, outline=PINK, width=3)
    for i, s in enumerate(ETIKET):
        d.text((76, ye + 22 + i * 64), s, font=font("Black", 50 if i else 48), fill=TEXT if i else PINK)
    y2 = ye + 260
    d.text((70, y2), "Bu ne döner?", font=font("Black", 52), fill=TEXT)
    yc = code_box(d, (40, y2 + 76), QS, size=44, w=1000, title="soru.sql")
    yb = yc + 24
    for i, (h, v) in enumerate([("A)", "900"), ("B)", "NULL")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 110], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 18), h + " " + v, font=font("Black", 62), fill=TEXT)
    pill(d, (70, yb + 126), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=46)
    assert yb + 126 + 80 < 1560, ("son kart taşıyor", yb)


print(reel("reel_30_sql_hatasi_9_kargo_ciro_dustu", zincir([(4.6, h_hook), (9.8, h_neden), (8.8, h_kart), (2.8, h_son)]),
           D, seed=269))
