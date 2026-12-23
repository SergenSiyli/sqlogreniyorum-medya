"""25 Aralık 2026 (Cuma) 18:00 tekil SQL hatası (seri etiketi yok; yeni seri Sergen onayı bekliyor).
Ankara cirosu: WHERE sehir = 'Ankara' → Ali, Deniz (900 TL); Excel'den gelen 'Ankara ' / ' Ankara' (Can, Mert) kayboldu.
Doğrusu: WHERE TRIM(sehir) = 'Ankara' → 4 bayi, 1670 TL.
18 Aralık 22:10 KARARI: yavaş tempo 4,6/9,8/8,8/2,8 = 26,0 sn, A/B şeridi YOK, iş/para senaryosu, başlangıç seviyesi, kayıp-sonuç kancası.
Son kart sorusu: SELECT LENGTH('Ankara '); A) 6 / B) 7 → B. Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-25/"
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


HOOK = [("Ankara cirosunu", TEXT), ("topladım.", TEXT), ("2 bayi kayboldu.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT bayi, tutar", "FROM satis", "WHERE sehir = 'Ankara';"]
QB = ["SELECT bayi, tutar", "FROM satis", "WHERE TRIM(sehir) = 'Ankara';"]
SAT = [("Ali", "'Ankara'", "geldi"), ("Ece", "'İzmir'", "elendi"), ("Can", "'Ankara '", "kayboldu"),
       ("Deniz", "'Ankara'", "geldi"), ("Mert", "' Ankara'", "kayboldu"), ("Ayşe", "'Bursa'", "elendi")]


def h_hook(d, t):
    pill(d, (70, 250), "SQL HATASI · Gizli boşluk", fill=CARD2, fg=MUTED, size=36)
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="rapor.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + 2 * lh + CS + 10
    x1 = 40 + 34 + d.textlength("WHERE ", font=fm)
    x2 = x1 + d.textlength("sehir = 'Ankara'", font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = 40 + 34 + d.textlength(QA[2], font=fm) + 6
        d.rectangle([xe, ly - CS - 4, xe + 5, ly], fill=TEXT)
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y + 36, 1040 + dx, y + 190], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80 + dx, y + 66), "2 bayi · 900 TL", font=font("Black", 66), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 226 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    d.text((40, 320), "Excel'den gelen şehirlerde boşluk var:", font=font("Bold", 40), fill=MUTED)
    y1 = table(d, (40, 380), ["bayi", "sehir", "sonuç"], SAT, [300, 330, 370], size=38,
               hl_rows=[2, 4] if R.visible(t, 2.0) else None, hl_col=RED)
    y = R.caption(d, t, "'Ankara ' ≠ 'Ankara': [boşluk da harf.]", y1 + 28, start=0.4, size=50, hl=PINK, weight="ExtraBold")
    y = R.caption(d, t, "= yalnız [birebir aynı] metni bulur.", y + 16, start=3.6, size=50, hl=YELLOW, weight="Bold")
    if R.visible(t, 6.0):
        d.text((60, y + 26), "Can 450 + Mert 320", font=mono(48, True), fill=TEXT)
        d.text((60, y + 96), "= 770 TL rapordan düştü", font=mono(48, True), fill=RED)


def h_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=46, w=1000, title="rapor.sql")
    if R.visible(t, 0.6):
        yy = y + 30 + R.rise(t, 0.6, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 170], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 22), "4 bayi · 1670 TL", font=font("Black", 60), fill=GREEN)
        d.text((80, yy + 104), "Can ve Mert geri geldi", font=font("Bold", 40), fill=MUTED)
    y = y + 30 + 170
    if R.visible(t, 1.8):
        yy = y + 30 + R.rise(t, 1.8, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: Excel'den gelen", font=font("Black", 60), fill=TEAL)
        d.text((80, yy + 108), "metne önce TRIM uygula.", font=font("Black", 60), fill=TEAL)
        d.text((80, yy + 196), "TRIM baştaki ve sondaki boşluğu siler", font=font("Black", 40), fill=TEXT)
        if R.visible(t, 3.2):
            d.text((70, yy + 320), "Rakam tutmuyorsa boşluklara bak.", font=font("ExtraBold", 40),
                   fill=YELLOW)


def h_son(d, t):
    yy = 250
    d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 24), "Her gün 18:00'de", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, yy + 102), "yeni bir SQL hatası", font=font("Black", 52), fill=PINK)
    d.text((80, yy + 172), "TAKİP ET", font=font("Black", 52), fill=PINK)
    d.text((370, yy + 186), "Kopya kartı için kaydet", font=font("Bold", 34), fill=MUTED)
    y2 = 600
    d.text((70, y2), "Bu sorgu ne döndürür?", font=font("Black", 56), fill=TEXT)
    code_box(d, (40, y2 + 90), ["SELECT LENGTH('Ankara ');"], size=48, w=1000, title="rapor.sql")
    yb = y2 + 330
    for i, (h, v) in enumerate([("A)", "6"), ("B)", "7")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 150], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 34), h + " " + v, font=font("Black", 66), fill=TEXT)
    pill(d, (70, yb + 180), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=50)


print(reel("reel_sql_hatasi_gizli_bosluk_trim", zincir([(4.6, h_hook), (9.8, h_neden), (8.8, h_kart), (2.8, h_son)]),
           D, seed=137))
