"""31 Aralık 2026 (Perşembe) 18:00 30 SQL HATASI · 8/30 'Kupon listesi boş çıktı'.
29 Aralık sabah TEK DEĞİŞİKLİK (b): sorgu 2 satıra sığmadığı için ilk karede KOD KUTUSU YOK; sonuç kutusu büyür
("Kupon listesi → 0 kişi", kırmızı, ≥64 px), kod NEDEN sahnesinde gelir. Ben-dili kanca (28 Aralık), çerçeve '30 SQL HATASI · 8/30'
(27 Aralık), etiketleme çağrısı (26 Aralık), tempo 4,6/9,8/8,8/2,8 = 26,0 sn.
musteri 7 kişi, siparis 7 satır; Zeynep, Burak, Selin hiç sipariş vermedi.
HAVING COUNT(*) = 0 → 0 satır (LEFT JOIN boş satırı COUNT(*) 1 sayar); doğrusu HAVING COUNT(s.id) = 0 → Burak, Selin, Zeynep.
Soru: Zeynep için LEFT JOIN + COUNT(*) → A) 1 / B) 0 → A.
Son kart: Yarın 9/30: Kargoyu ekledim, ciro düştü (SUM(tutar + kargo), kargo NULL; ön kontrol sql_dogrula.py).
Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-31/"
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


HOOK = [("Sipariş vermeyene", TEXT), ("kupon atacaktım:", TEXT), ("liste boş çıktı.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT m.ad FROM musteri m", "LEFT JOIN siparis s", "  ON s.musteri_id = m.id", "GROUP BY m.ad",
      "HAVING COUNT(*) = 0;"]
QB = QA[:4] + ["HAVING COUNT(s.id) = 0;"]
ETIKET = ["Kupon listesini hazırlayan", "iş arkadaşını yorumda etiketle,", "kimse kuponsuz kalmasın."]
SERI = "30 SQL HATASI · 8/30"


def h_hook(d, t):
    pill(d, (70, 240), SERI, fill=YELLOW, size=44)
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 50
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y0, 1040 + dx, y0 + 300], radius=26, fill=CARD, outline=RED, width=4)
    d.text((80 + dx, y0 + 30), "Kupon listesi", font=font("Black", 72), fill=TEXT)
    d.text((80 + dx, y0 + 140), "→ 0 kişi", font=font("Black", 110), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y0 + 340 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


ROWS = [("Ayşe", "3 sipariş", 3, False), ("Zeynep", "boş satır", 1, True), ("Burak", "boş satır", 1, True),
        ("Selin", "boş satır", 1, True)]


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    y = code_box(d, (40, 320), QA, size=40, w=1000, title="kupon_listesi.sql")
    fm = mono(40)
    ly = 320 + 34 + 56 + 4 * int(40 * 1.5) + 40 + 2
    p = min(max((t - 0.3) / 0.6, 0), 1)
    if p > 0:
        # HAVING COUNT(*) satırının altını sarı çiz
        x1 = 40 + 34 + d.textlength("HAVING ", font=fm)
        x2 = 40 + 34 + d.textlength("HAVING COUNT(*)", font=fm)
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    y = R.caption(d, t, "LEFT JOIN, sipariş vermeyene de [1 boş satır] açar. COUNT(*) onu da sayar:", y + 30,
                  start=0.6, size=46, hl=PINK, weight="ExtraBold")
    if R.visible(t, 3.0):
        yy = y + 24
        for i, (ad, ack, n, bos) in enumerate(ROWS):
            if not R.visible(t, 3.0 + i * 0.5):
                break
            cy = yy + i * 86
            col = RED if bos else MUTED
            d.rounded_rectangle([40, cy, 1040, cy + 74], radius=16, fill=CARD2, outline=col, width=2)
            d.text((70, cy + 14), ad, font=font("Bold", 42), fill=TEXT)
            d.text((330, cy + 16), ack, font=font("Bold", 38), fill=MUTED)
            d.text((700, cy + 12), f"COUNT(*) = {n}", font=font("Black", 42), fill=col)
        y = yy + 4 * 86
    if R.visible(t, 6.2):
        d.text((60, y + 24), "Kimse 0 değil →", font=font("Black", 60), fill=RED)
        d.text((60, y + 100), "liste boş.", font=font("Black", 60), fill=RED)


def h_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 340), QB, size=42, w=1000, title="kupon_listesi.sql")
    if R.visible(t, 0.6):
        yy = y + 30 + R.rise(t, 0.6, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 180], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 22), "Kupon listesi → 3 kişi", font=font("Black", 64), fill=GREEN)
        d.text((80, yy + 108), "Burak, Selin, Zeynep", font=font("Bold", 44), fill=MUTED)
    y = y + 30 + 180
    if R.visible(t, 1.8):
        yy = y + 30 + R.rise(t, 1.8, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 300], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: LEFT JOIN'den sonra", font=font("Black", 54), fill=TEAL)
        d.text((80, yy + 104), "COUNT(sağ tablonun id'si)", font=font("Black", 54), fill=TEAL)
        d.text((80, yy + 200), "COUNT(*) boş satırı da 1 sayar", font=font("Black", 42), fill=TEXT)


QS = ["SELECT COUNT(*) FROM musteri m", "LEFT JOIN siparis s", "  ON s.musteri_id = m.id", "WHERE m.ad = 'Zeynep';"]


def h_son(d, t):
    yy = 230
    d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 24), "Yarın 9/30:", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, yy + 102), "Kargoyu ekledim, ciro düştü", font=font("Black", 52), fill=PINK)
    d.rounded_rectangle([80, yy + 176, 400, yy + 256], radius=40, fill=PINK)
    d.text((112, yy + 188), "+ Takip et", font=font("Black", 46), fill=BG)
    d.text((430, yy + 194), "Kopya kartı için kaydet", font=font("Bold", 34), fill=MUTED)
    ye = yy + 320
    d.rounded_rectangle([40, ye, 1040, ye + 230], radius=26, fill=CARD2, outline=PINK, width=3)
    for i, s in enumerate(ETIKET):
        d.text((76, ye + 22 + i * 64), s, font=font("Black", 50 if i else 48), fill=TEXT if i else PINK)
    y2 = ye + 260
    d.text((70, y2), "Zeynep için ne döner?", font=font("Black", 52), fill=TEXT)
    yc = code_box(d, (40, y2 + 76), QS, size=36, w=1000, title="kupon_listesi.sql")
    yb = yc + 24
    for i, (h, v) in enumerate([("A)", "1"), ("B)", "0")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 110], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 18), h + " " + v, font=font("Black", 62), fill=TEXT)
    pill(d, (70, yb + 126), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=46)
    assert yb + 126 + 80 < 1560, ("son kart taşıyor", yb)


print(reel("reel_30_sql_hatasi_8_kupon_listesi_bos", zincir([(4.6, h_hook), (9.8, h_neden), (8.8, h_kart), (2.8, h_son)]),
           D, seed=268))
