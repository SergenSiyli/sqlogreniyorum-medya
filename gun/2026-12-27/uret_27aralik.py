"""27 Aralık 2026 (Pazar) 18:00 SQL hatası #4 'Aralık raporu 31'ini yuttu'.
25 Aralık sabah TEK DEĞİŞİKLİK: kanca = TL farkı ('Aralık cirosu 14.200 TL olmalıydı, rapor 7.350 TL dedi'); 'N'si kayboldu' kalıbı YOK.
fatura 7 satır, tarih saatli TEXT. BETWEEN '2026-12-01' AND '2026-12-31' → 7350 (Ece, Can, Deniz); 31 Aralık 10:40 Mert 4200 + 19:25 Ayşe 2650 düşer.
Doğrusu: tarih >= '2026-12-01' AND tarih < '2027-01-01' → 14200 (5 fatura). Tempo 4,6/9,8/8,8/2,8 = 26,0 sn.
Son kart: Yarın #5: JOIN ciroyu ikiye katladı; soru WHERE tarih = '2026-12-31' kaç satır? A) 2 / B) 0 → B.
Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-27/"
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


HOOK = [("Aralık cirosu", TEXT), ("14.200 TL olmalıydı.", TEXT), ("Rapor 7.350 TL dedi.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["BETWEEN '2026-12-01'", "    AND '2026-12-31'"]
QB = ["WHERE tarih >= '2026-12-01'", "  AND tarih <  '2027-01-01'"]


def h_hook(d, t):
    pill(d, (70, 250), "SQL HATASI #4 · BETWEEN", fill=CARD2, fg=MUTED, size=36)
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    y = code_box(d, (40, y0), QA, size=54, w=1000, title="aralik_raporu.sql")
    fm = mono(54)
    ly = y0 + 34 + 56 + 2 * 54 + 30
    x1 = 40 + 34 + d.textlength("    AND ", font=fm) - 4
    x2 = 40 + 34 + d.textlength(QA[1], font=fm) + 4
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 8], fill=YELLOW)
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y + 36, 1040 + dx, y + 190], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80 + dx, y + 62), "SUM → 7.350 TL", font=font("Black", 72), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 226 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


ROWS = [("Ece", "01.12 09:15", "2.400", True), ("Can", "12.12 14:30", "3.100", True),
        ("Deniz", "20.12 11:05", "1.850", True), ("Mert", "31.12 10:40", "4.200", False),
        ("Ayşe", "31.12 19:25", "2.650", False)]


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    y = R.caption(d, t, "tarih sütununda [saat de var.] '2026-12-31' = 31 Aralık [00:00]", 320,
                  start=0.0, size=46, hl=PINK, weight="ExtraBold")
    if R.visible(t, 1.6):
        yy = y + 24
        d.rounded_rectangle([40, yy, 1040, yy + 150], radius=22, fill=CARD, outline=RED, width=3)
        d.text((70, yy + 18), "'2026-12-31 10:40'", font=mono(46, True), fill=TEXT)
        d.text((70, yy + 82), "> '2026-12-31'  → dışarıda", font=mono(42, True), fill=RED)
        y = yy + 150
    if R.visible(t, 3.4):
        fy, fm = font("Bold", 42), mono(42)
        yy = y + 30
        for i, (ad, tr, tl, ok) in enumerate(ROWS):
            if not R.visible(t, 3.4 + i * 0.35):
                break
            cy = yy + i * 78
            col = TEXT if ok else RED
            d.rounded_rectangle([40, cy, 1040, cy + 66], radius=16, fill=CARD if ok else CARD2,
                                outline=GREEN if ok else RED, width=2)
            d.text((70, cy + 10), ad, font=fy, fill=col)
            d.text((330, cy + 12), tr, font=fm, fill=MUTED if ok else RED)
            d.text((860, cy + 10), tl, font=fy, fill=col)
            if not ok:
                d.line([60, cy + 34, 1020, cy + 34], fill=RED, width=5)
        y = yy + 5 * 78
    if R.visible(t, 6.0):
        d.text((60, y + 30), "31 Aralık: 6.850 TL rapora", font=font("Black", 54), fill=RED)
        d.text((60, y + 100), "hiç girmedi.", font=font("Black", 54), fill=RED)


def h_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), ["SELECT SUM(tutar)", "FROM fatura"] + QB + [";"][:0], size=46, w=1000,
                 title="aralik_raporu.sql")
    if R.visible(t, 0.6):
        yy = y + 30 + R.rise(t, 0.6, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 170], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 22), "SUM → 14.200 TL", font=font("Black", 60), fill=GREEN)
        d.text((80, yy + 104), "5 fatura, 31 Aralık dahil", font=font("Bold", 40), fill=MUTED)
    y = y + 30 + 170
    if R.visible(t, 1.8):
        yy = y + 30 + R.rise(t, 1.8, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: saatli tarihte", font=font("Black", 60), fill=TEAL)
        d.text((80, yy + 108), "< ertesi günün başı.", font=font("Black", 60), fill=TEAL)
        d.text((80, yy + 196), "BETWEEN son günü gece 00:00'da keser", font=font("Black", 38), fill=TEXT)


def h_son(d, t):
    yy = 250
    d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 24), "Yarın #5:", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, yy + 102), "JOIN ciroyu ikiye katladı", font=font("Black", 52), fill=PINK)
    d.rounded_rectangle([80, yy + 176, 400, yy + 256], radius=40, fill=PINK)
    d.text((112, yy + 188), "+ Takip et", font=font("Black", 46), fill=BG)
    d.text((430, yy + 194), "Kopya kartı için kaydet", font=font("Bold", 34), fill=MUTED)
    y2 = 600
    d.text((70, y2), "Bu sorgu kaç satır döner?", font=font("Black", 56), fill=TEXT)
    code_box(d, (40, y2 + 90), ["SELECT * FROM fatura", "WHERE tarih = '2026-12-31';"], size=46, w=1000,
             title="aralik_raporu.sql")
    yb = y2 + 400
    for i, (h, v) in enumerate([("A)", "2"), ("B)", "0")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 150], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 34), h + " " + v, font=font("Black", 66), fill=TEXT)
    pill(d, (70, yb + 180), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=50)


print(reel("reel_sql_hatasi_4_between_31_aralik", zincir([(4.6, h_hook), (9.8, h_neden), (8.8, h_kart), (2.8, h_son)]),
           D, seed=264))
