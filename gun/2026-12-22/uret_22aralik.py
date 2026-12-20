"""22 Aralık 2026 (Salı) 18:00 Gün 29/30 UPDATE (v5 koyu kod editörü + v6 "30 Günde SQL").
Herkese %10 zam: UPDATE personel SET maas = maas * (1 + 10/100) → 10/100 tam sayı bölmesi = 0 → maaşlar aynı (4 satır güncellendi, zam 0).
Doğrusu: maas * 110 / 100 (önce çarp, sonra böl) → Ali 33000, Ayşe 46200, Can 30800, Ece 38500.
18 Aralık 22:10 KARARI: yavaş tempo (kanca 4,6 · NEDEN 9,8 · DOĞRUSU 8,8 · son kart 2,8 = 26,0 sn), A/B şeridi YOK,
iş/para senaryosu, başlangıç seviyesi, kayıp-sonuç kancası. Son kart sorusu: 10/100.0 yazsam? A) Zam girer / B) Yine 0 → A.
Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-22/"
SERIT_T = 2.5
CS = 50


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


HOOK = [("Herkese %10 zam", TEXT), ("girdim.", TEXT), ("Zam 0 TL çıktı.", PINK)]
print("fit_size UPDATE:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["UPDATE personel", "SET maas = maas * (1 + 10/100);"]
QB = ["UPDATE personel", "SET maas = maas * 110 / 100;"]
PER = [("Ali", 30000, 30000), ("Ayşe", 42000, 42000), ("Can", 28000, 28000), ("Ece", 35000, 35000)]


def h_hook(d, t):
    pill(d, (70, 250), "GÜN 29/30 · UPDATE", fill=CARD2, fg=MUTED, size=36)
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="zam.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + lh + CS + 10
    x1 = 40 + 34 + d.textlength("SET maas = maas * (1 + ", font=fm)
    x2 = x1 + d.textlength("10/100", font=fm)
    print_w = 40 + 34 + d.textlength(QA[1], font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = print_w + 6
        d.rectangle([xe, ly - CS - 4, xe + 5, ly], fill=TEXT)
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y + 40, 1040 + dx, y + 194], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80 + dx, y + 70), "Ali: 30000 → 30000", font=font("Black", 66), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 240 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    d.text((40, 320), "personel (UPDATE'ten önce / sonra)", font=font("Bold", 40), fill=MUTED)
    y1 = table(d, (40, 380), ["ad", "önce", "sonra"], PER, [300, 350, 350], size=42,
               hl_rows=[0, 1, 2, 3] if R.visible(t, 3.0) else None, hl_col=RED)
    y = R.caption(d, t, "10 ve 100 [tam sayı].", y1 + 30, start=0.4, size=56, hl=YELLOW, weight="ExtraBold")
    y = R.caption(d, t, "Küsurat atılır: 0,1 → [0].", y + 20, start=3.0, size=56, hl=YELLOW, weight="Bold")
    y = R.caption(d, t, "maas × (1 + 0) = [aynı maaş].", y + 20, start=5.4, size=56, hl=PINK, weight="Bold")
    if R.visible(t, 7.4):
        d.text((70, y + 26), "10/100 = 0", font=mono(120, True), fill=RED)
        d.text((70, y + 190), "(SQLite, PostgreSQL, SQL Server)", font=font("Bold", 36), fill=MUTED)


def h_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=48, w=1000, title="zam.sql")
    if R.visible(t, 0.6):
        yy = y + 30 + R.rise(t, 0.6, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 190], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 24), "Ali: 30000 → 33000", font=font("Black", 62), fill=GREEN)
        d.text((80, yy + 120), "Ayşe 46200 · Can 30800 · Ece 38500", font=font("Bold", 38), fill=MUTED)
    y = y + 30 + 190
    if R.visible(t, 1.8):
        yy = y + 30 + R.rise(t, 1.8, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: Önce çarp,", font=font("Black", 60), fill=TEAL)
        d.text((80, yy + 108), "sonra böl.", font=font("Black", 60), fill=TEAL)
        d.text((80, yy + 196), "10/100 tam sayıda 0 olur.", font=font("Black", 48), fill=TEXT)
        if R.visible(t, 3.2):
            d.text((70, yy + 320), "UPDATE'ten önce hesabı SELECT ile dene.", font=font("ExtraBold", 40),
                   fill=YELLOW)


def h_son(d, t):
    yy = 250
    d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 24), "Her bölüm tek başına izlenir", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, yy + 102), "Gün 1'den başla → profil", font=font("Black", 52), fill=PINK)
    d.text((80, yy + 172), "TAKİP ET", font=font("Black", 52), fill=PINK)
    d.text((370, yy + 186), "Yarın Gün 30: Çalışma sırası", font=font("Bold", 34), fill=MUTED)
    y2 = 600
    d.text((70, y2), "100.0 yazsam zam girer mi?", font=font("Black", 56), fill=TEXT)
    code_box(d, (40, y2 + 90), ["UPDATE personel", "SET maas = maas * (1 + 10/100.0);"], size=44, w=1000,
             title="zam.sql")
    yb = y2 + 390
    for i, (h, v) in enumerate([("A)", "Girer"), ("B)", "Yine 0")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 150], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 34), h + " " + v, font=font("Black", 66), fill=TEXT)
    pill(d, (70, yb + 190), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=50)


print(reel("reel_30gun_sql_gun29_update", zincir([(4.6, h_hook), (9.8, h_neden), (8.8, h_kart), (2.8, h_son)]),
           D, seed=129))
