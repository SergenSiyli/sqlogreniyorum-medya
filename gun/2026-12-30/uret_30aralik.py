"""30 Aralık 2026 (Çarşamba) 18:00 30 SQL HATASI · 7/30 'Müşteri sayısı 3'e katlandı'.
28 Aralık sabah TEK DEĞİŞİKLİK: kanca BEN-DİLİ EYLEM + SONUÇ ("Yıl sonu raporu için müşterimi saydım: 5 kişi, 15 çıktı"),
"X olmalıydı, rapor Y dedi" kalıbı YOK. Seri çerçevesi '30 SQL HATASI · 7/30' (27 Aralık), etiketleme çağrısı (26 Aralık),
tempo 4,6/9,8/8,8/2,8 = 26,0 sn. siparis 15 satır, 5 müşteri (Ayşe 5, Mehmet 4, Can 3, Ece 2, Deniz 1).
SELECT COUNT(musteri) → 15; doğrusu COUNT(DISTINCT musteri) → 5. Soru: COUNT(DISTINCT musteri) WHERE musteri <> 'Ayşe' → A) 4 / B) 10 → A.
Son kart: Yarın 8/30: Kupon listesi boş çıktı (LEFT JOIN + COUNT(*) sipariş vermeyeni 1 sayar; ön kontrol sql_dogrula.py).
Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-30/"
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



HOOK = [("Yıl sonu raporu için", TEXT), ("müşterimi saydım:", TEXT), ("5 kişi, 15 çıktı.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT COUNT(musteri)", "FROM siparis;"]
QB = ["SELECT COUNT(DISTINCT musteri)", "FROM siparis;"]
ETIKET = ["Müşterileri sayan iş arkadaşını", "yorumda etiketle,", "raporu şişirmesin."]
SERI = "30 SQL HATASI · 7/30"


def h_hook(d, t):
    pill(d, (70, 240), SERI, fill=YELLOW, size=44)
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    cs = 54
    y = code_box(d, (40, y0), QA, size=cs, w=1000, title="yilsonu_rapor.sql")
    fm = mono(cs)
    ly = y0 + 34 + 56 + cs - 2
    x1 = 40 + 34 + d.textlength("SELECT ", font=fm)
    x2 = 40 + 34 + d.textlength("SELECT COUNT(musteri)", font=fm) + 4
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 8], fill=YELLOW)
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y + 36, 1040 + dx, y + 190], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80 + dx, y + 62), "Müşteri → 15", font=font("Black", 72), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 226 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


ROWS = [("Ayşe", 5), ("Mehmet", 4), ("Can", 3), ("Ece", 2), ("Deniz", 1)]


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    y = R.caption(d, t, "COUNT [satır] sayar, kişiyi değil. Ayşe 5 sipariş verdi, 5 kez sayıldı.", 320,
                  start=0.0, size=48, hl=PINK, weight="ExtraBold")
    if R.visible(t, 2.4):
        fy = font("Bold", 44)
        yy = y + 30
        for i, (ad, n) in enumerate(ROWS):
            if not R.visible(t, 2.4 + i * 0.45):
                break
            cy = yy + i * 92
            d.rounded_rectangle([40, cy, 1040, cy + 78], radius=16, fill=CARD2, outline=RED if n > 1 else GREEN, width=2)
            d.text((70, cy + 14), ad, font=fy, fill=TEXT)
            for k in range(n):
                d.rounded_rectangle([300 + k * 70, cy + 16, 350 + k * 70, cy + 62], radius=10, fill=RED if n > 1 else GREEN)
            d.text((700, cy + 14), f"{n} kez sayıldı", font=font("Black", 40), fill=RED if n > 1 else GREEN)
        y = yy + 5 * 92
    if R.visible(t, 5.6):
        d.text((60, y + 30), "5 müşteri, 15 sipariş:", font=font("Black", 56), fill=RED)
        d.text((60, y + 104), "rapor 3'e katlandı.", font=font("Black", 56), fill=RED)


def h_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=50, w=1000, title="yilsonu_rapor.sql")
    if R.visible(t, 0.6):
        yy = y + 30 + R.rise(t, 0.6, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 170], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 22), "Müşteri → 5", font=font("Black", 64), fill=GREEN)
        d.text((80, yy + 104), "15 sipariş, 5 farklı kişi", font=font("Bold", 40), fill=MUTED)
    y = y + 30 + 170
    if R.visible(t, 1.8):
        yy = y + 30 + R.rise(t, 1.8, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: kişi sayarken", font=font("Black", 60), fill=TEAL)
        d.text((80, yy + 108), "COUNT(DISTINCT ...)", font=font("Black", 60), fill=TEAL)
        d.text((80, yy + 196), "COUNT tek başına satır sayar", font=font("Black", 40), fill=TEXT)


def h_son(d, t):
    yy = 230
    d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 24), "Yarın 8/30:", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, yy + 102), "Kupon listesi boş çıktı", font=font("Black", 52), fill=PINK)
    d.rounded_rectangle([80, yy + 176, 400, yy + 256], radius=40, fill=PINK)
    d.text((112, yy + 188), "+ Takip et", font=font("Black", 46), fill=BG)
    d.text((430, yy + 194), "Kopya kartı için kaydet", font=font("Bold", 34), fill=MUTED)
    ye = yy + 320
    d.rounded_rectangle([40, ye, 1040, ye + 230], radius=26, fill=CARD2, outline=PINK, width=3)
    for i, s in enumerate(ETIKET):
        d.text((76, ye + 22 + i * 64), s, font=font("Black", 50 if i else 48), fill=TEXT if i else PINK)
    y2 = ye + 270
    d.text((70, y2), "Bu sorgu kaç döndürür?", font=font("Black", 52), fill=TEXT)
    code_box(d, (40, y2 + 80), ["SELECT COUNT(DISTINCT musteri)", "FROM siparis", "WHERE musteri <> 'Ayşe';"],
             size=38, w=1000, title="yilsonu_rapor.sql")
    yb = y2 + 390
    for i, (h, v) in enumerate([("A)", "4"), ("B)", "10")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 120], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 22), h + " " + v, font=font("Black", 62), fill=TEXT)
    pill(d, (70, yb + 140), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=46)


print(reel("reel_30_sql_hatasi_7_musteri_3e_katlandi", zincir([(4.6, h_hook), (9.8, h_neden), (8.8, h_kart), (2.8, h_son)]),
           D, seed=267))
