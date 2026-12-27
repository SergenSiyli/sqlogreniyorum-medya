"""29 Aralık 2026 (Salı) 18:00 30 SQL HATASI · 6/30 'Yılbaşı indirimi herkese gitti'.
27 Aralık sabah TEK DEĞİŞİKLİK: seri çerçevesi sınırlı kurs → '30 SQL HATASI · 6/30' sarı büyük etiket (kapak + ilk kare),
açıklama 5. satır + #30sqlhatası, son kart 'Yarın 7/30'. Kanca TL farkı (27 Aralık: aynı), etiketleme çağrısı (26 Aralık), tempo 4,6/9,8/8,8/2,8.
urun 7 satır; Elektronik ve Beyaz eşya hariç %20 → WHERE kategori <> 'Elektronik' OR kategori <> 'Beyaz eşya' → 7 satır, 14.990 TL indirim;
doğrusu NOT IN ('Elektronik', 'Beyaz eşya') → 4 satır, 490 TL. Soru: <> 'Elektronik' AND <> 'Oyuncak' kaç ürün? A) 7 / B) 3 → B.
Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-29/"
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



HOOK = [("Yılbaşı indirimi", TEXT), ("490 TL olmalıydı.", TEXT), ("Giden: 14.990 TL.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["WHERE kategori <> 'Elektronik'", "   OR kategori <> 'Beyaz eşya'"]
QB = ["UPDATE urun", "SET fiyat = fiyat * 80 / 100", "WHERE kategori NOT IN", "  ('Elektronik', 'Beyaz eşya');"]
ETIKET = ["Bu indirimi giren iş arkadaşını", "yorumda etiketle,", "kasayı boşaltmasın."]
SERI = "30 SQL HATASI · 6/30"


def h_hook(d, t):
    pill(d, (70, 240), SERI, fill=YELLOW, size=44)
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    cs = 50
    y = code_box(d, (40, y0), QA, size=cs, w=1000, title="yilbasi_indirim.sql")
    fm = mono(cs)
    ly = y0 + 34 + 56 + int(cs * 1.5) + cs - 2
    x1 = 40 + 34 + d.textlength("   ", font=fm)
    x2 = 40 + 34 + d.textlength("   OR", font=fm) + 4
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 8], fill=YELLOW)
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y + 36, 1040 + dx, y + 190], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80 + dx, y + 62), "İndirim → 14.990 TL", font=font("Black", 72), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 226 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


ROWS = [("Lego", "1 OR 1", True), ("Roman", "1 OR 1", True), ("Defter", "1 OR 1", True), ("Puzzle", "1 OR 1", True),
        ("Telefon", "0 OR 1", False), ("Kulaklık", "0 OR 1", False), ("Buzdolabı", "1 OR 0", False)]


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    y = R.caption(d, t, "Telefon Elektronik ama [Beyaz eşya değil]. OR'da [biri] doğruysa yeter: her ürün indirime girdi.", 320,
                  start=0.0, size=46, hl=PINK, weight="ExtraBold")
    if R.visible(t, 2.4):
        fy, fm = font("Bold", 42), mono(42)
        yy = y + 30
        for i, (ad, ex, ok) in enumerate(ROWS):
            if not R.visible(t, 2.4 + i * 0.35):
                break
            cy = yy + i * 78
            col = TEXT if ok else RED
            d.rounded_rectangle([40, cy, 1040, cy + 66], radius=16, fill=CARD if ok else CARD2,
                                outline=GREEN if ok else RED, width=2)
            d.text((70, cy + 10), ad, font=fy, fill=col)
            d.text((360, cy + 12), ex + " = 1", font=fm, fill=MUTED if ok else RED)
            d.text((780, cy + 10), "indirim" if ok else "yanlış!", font=font("Black", 40), fill=GREEN if ok else RED)
        y = yy + 7 * 78
    if R.visible(t, 5.6):
        d.text((60, y + 30), "7 ürünün 7'si indirimde:", font=font("Black", 54), fill=RED)
        d.text((60, y + 100), "+14.500 TL fazladan.", font=font("Black", 54), fill=RED)


def h_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=46, w=1000, title="yilbasi_indirim.sql")
    if R.visible(t, 0.6):
        yy = y + 30 + R.rise(t, 0.6, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 170], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 22), "İndirim → 490 TL", font=font("Black", 60), fill=GREEN)
        d.text((80, yy + 104), "4 ürün, Elektronik ve Beyaz eşya hariç", font=font("Bold", 40), fill=MUTED)
    y = y + 30 + 170
    if R.visible(t, 1.8):
        yy = y + 30 + R.rise(t, 1.8, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: hariç tutarken", font=font("Black", 60), fill=TEAL)
        d.text((80, yy + 108), "OR değil, NOT IN.", font=font("Black", 60), fill=TEAL)
        d.text((80, yy + 196), "UPDATE'ten önce SELECT ile satıra bak", font=font("Black", 36), fill=TEXT)


def h_son(d, t):
    yy = 230
    d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 24), "Yarın 7/30:", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, yy + 102), "Müşteri sayısı 3'e katlandı", font=font("Black", 52), fill=PINK)
    d.rounded_rectangle([80, yy + 176, 400, yy + 256], radius=40, fill=PINK)
    d.text((112, yy + 188), "+ Takip et", font=font("Black", 46), fill=BG)
    d.text((430, yy + 194), "Kopya kartı için kaydet", font=font("Bold", 34), fill=MUTED)
    ye = yy + 320
    d.rounded_rectangle([40, ye, 1040, ye + 230], radius=26, fill=CARD2, outline=PINK, width=3)
    for i, s in enumerate(ETIKET):
        d.text((76, ye + 22 + i * 64), s, font=font("Black", 50 if i else 48), fill=TEXT if i else PINK)
    y2 = ye + 270
    d.text((70, y2), "Bu sorgu kaç ürün döndürür?", font=font("Black", 52), fill=TEXT)
    code_box(d, (40, y2 + 80), ["SELECT * FROM urun", "WHERE kategori <> 'Elektronik'", "  AND kategori <> 'Oyuncak';"],
             size=38, w=1000, title="yilbasi_indirim.sql")
    yb = y2 + 390
    for i, (h, v) in enumerate([("A)", "7"), ("B)", "3")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 120], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 22), h + " " + v, font=font("Black", 62), fill=TEXT)
    pill(d, (70, yb + 140), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=46)


print(reel("reel_30_sql_hatasi_6_yilbasi_indirimi", zincir([(4.6, h_hook), (9.8, h_neden), (8.8, h_kart), (2.8, h_son)]),
           D, seed=266))
