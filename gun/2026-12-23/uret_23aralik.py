"""23 Aralık 2026 (Çarşamba) 18:00 Gün 30/30 (FİNAL) Sorgu çalışma sırası (v5 koyu kod editörü + v6 "30 Günde SQL").
1000 TL üstü harcayan müşteriler: WHERE tutar > 1000 ... GROUP BY musteri → yalnız Ali 1200 (Ece 1300, Can 1150 kayboldu; Ali'nin toplamı da 1500 değil).
Doğrusu: GROUP BY musteri HAVING SUM(tutar) > 1000 → Ali 1500, Can 1150, Ece 1300.
18 Aralık 22:10 KARARI: yavaş tempo (kanca 4,6 · NEDEN 9,8 · DOĞRUSU 8,8 · son kart 2,8 = 26,0 sn), A/B şeridi YOK,
iş/para senaryosu, başlangıç seviyesi, kayıp-sonuç kancası. Son kart sorusu: > 1200 yazsam kaç müşteri? A) 3 / B) 2 → B.
Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-23/"
SERIT_T = 2.5
CS = 48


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


HOOK = [("1000 TL üstü", TEXT), ("harcayanları aradım.", TEXT), ("2'si kayboldu.", PINK)]
print("fit_size SIRA:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT musteri, SUM(tutar)", "FROM siparis WHERE tutar > 1000", "GROUP BY musteri;"]
QB = ["SELECT musteri, SUM(tutar)", "FROM siparis GROUP BY musteri", "HAVING SUM(tutar) > 1000;"]
SIP = [("Ali", 1200, "geçti"), ("Ali", 300, "elendi"), ("Ece", 600, "elendi"), ("Ece", 700, "elendi"),
       ("Can", 500, "elendi"), ("Can", 650, "elendi"), ("Deniz", 900, "elendi")]


def h_hook(d, t):
    pill(d, (70, 250), "GÜN 30/30 · ÇALIŞMA SIRASI", fill=CARD2, fg=MUTED, size=36)
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="rapor.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + lh + CS + 10
    x1 = 40 + 34 + d.textlength("FROM siparis ", font=fm)
    x2 = x1 + d.textlength("WHERE tutar > 1000", font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = 40 + 34 + d.textlength(QA[2], font=fm) + 6
        ly3 = ly + lh
        d.rectangle([xe, ly3 - CS - 4, xe + 5, ly3], fill=TEXT)
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y + 36, 1040 + dx, y + 190], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80 + dx, y + 66), "Sadece Ali: 1200", font=font("Black", 66), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 226 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    d.text((40, 320), "WHERE her siparişe TEK TEK bakar:", font=font("Bold", 40), fill=MUTED)
    y1 = table(d, (40, 380), ["musteri", "tutar", "> 1000?"], SIP, [330, 300, 370], size=38,
               hl_rows=[0] if R.visible(t, 2.0) else None, hl_col=GREEN)
    y = R.caption(d, t, "Ece 1300, Can 1150 [elendi].", y1 + 28, start=0.4, size=54, hl=PINK, weight="ExtraBold")
    y = R.caption(d, t, "Toplam, WHERE'den [sonra] hesaplanır.", y + 16, start=3.6, size=50, hl=YELLOW, weight="Bold")
    if R.visible(t, 6.0):
        d.text((60, y + 26), "FROM → WHERE → GROUP BY", font=mono(48, True), fill=TEXT)
        d.text((60, y + 96), "→ HAVING → SELECT", font=mono(48, True), fill=YELLOW)


def h_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=46, w=1000, title="rapor.sql")
    if R.visible(t, 0.6):
        yy = y + 30 + R.rise(t, 0.6, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 170], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 22), "Ali 1500 · Ece 1300", font=font("Black", 60), fill=GREEN)
        d.text((80, yy + 104), "Can 1150 · 3 müşteri", font=font("Bold", 40), fill=MUTED)
    y = y + 30 + 170
    if R.visible(t, 1.8):
        yy = y + 30 + R.rise(t, 1.8, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: Toplama göre", font=font("Black", 60), fill=TEAL)
        d.text((80, yy + 108), "süzmek için HAVING.", font=font("Black", 60), fill=TEAL)
        d.text((80, yy + 196), "WHERE, gruplamadan önce çalışır.", font=font("Black", 44), fill=TEXT)
        if R.visible(t, 3.2):
            d.text((70, yy + 320), "Satıra göre WHERE · Gruba göre HAVING", font=font("ExtraBold", 40),
                   fill=YELLOW)


def h_son(d, t):
    yy = 250
    d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 24), "30 gün bitti, teşekkürler!", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, yy + 102), "Gün 1'den başla → profil", font=font("Black", 52), fill=PINK)
    d.text((80, yy + 172), "TAKİP ET", font=font("Black", 52), fill=PINK)
    d.text((370, yy + 186), "Her gün 18:00'de yeni hata", font=font("Bold", 34), fill=MUTED)
    y2 = 600
    d.text((70, y2), "> 1200 yazsam kaç müşteri?", font=font("Black", 56), fill=TEXT)
    code_box(d, (40, y2 + 90), ["... GROUP BY musteri", "HAVING SUM(tutar) > 1200;"], size=44, w=1000,
             title="rapor.sql")
    yb = y2 + 390
    for i, (h, v) in enumerate([("A)", "3"), ("B)", "2")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 150], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 34), h + " " + v, font=font("Black", 66), fill=TEXT)
    pill(d, (70, yb + 190), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=50)


print(reel("reel_30gun_sql_gun30_calisma_sirasi", zincir([(4.6, h_hook), (9.8, h_neden), (8.8, h_kart), (2.8, h_son)]),
           D, seed=130))
