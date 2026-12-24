"""26 Aralık 2026 (Cumartesi) 18:00 SQL hatası #3 (24 Aralık sabah TEK DEĞİŞİKLİK: kapak etiketi 'SQL hatası #N' + yarının konusu).
Tek müşteriyi silmek: DELETE FROM musteri; / WHERE id = 4; → ilk komut 6 satırı siler, ikinci 'near "WHERE": syntax error'. COUNT(*) → 0, 4350 TL bakiye.
Doğrusu: önce SELECT ... WHERE id = 4 (Deniz), sonra DELETE FROM musteri WHERE id = 4; → 1 satır, 5 kaldı.
Tempo 4,6/9,8/8,8/2,8 = 26,0 sn. Son kart: Yarın #4: Aralık raporu 31'ini yuttu; soru WHERE id > 4 → A) 4.
Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-26/"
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



HOOK = [("Tek müşteriyi", TEXT), ("silecektim.", TEXT), ("6'sı birden gitti.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["DELETE FROM musteri;", "WHERE id = 4;"]
QB = ["SELECT * FROM musteri", "WHERE id = 4;  -- önce bak", "", "DELETE FROM musteri", "WHERE id = 4;"]
MUS = [("1", "Ali", "1200"), ("2", "Ece", "450"), ("3", "Can", "800"),
       ("4", "Deniz", "300"), ("5", "Mert", "950"), ("6", "Ayşe", "650")]


def h_hook(d, t):
    pill(d, (70, 250), "SQL HATASI #3 · DELETE", fill=CARD2, fg=MUTED, size=36)
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    y = code_box(d, (40, y0), QA, size=54, w=1000, title="sil.sql")
    fm = mono(54)
    ly = y0 + 34 + 56 + 54 + 10
    x1 = 40 + 34 + d.textlength("DELETE FROM musteri", font=fm) - 6
    x2 = x1 + d.textlength(";", font=fm) + 12
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 8], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = 40 + 34 + d.textlength(QA[0], font=fm) + 6
        d.rectangle([xe, ly - 54 - 4, xe + 5, ly], fill=TEXT)
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y + 36, 1040 + dx, y + 190], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80 + dx, y + 66), "6 satır silindi", font=font("Black", 66), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 226 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    y = R.caption(d, t, "; = [komut bitti.] SQL iki ayrı komut gördü:", 320, start=0.0, size=46, hl=PINK, weight="ExtraBold")
    if R.visible(t, 1.2):
        yy = y + 20
        d.rounded_rectangle([40, yy, 1040, yy + 130], radius=22, fill=CARD, outline=RED, width=3)
        d.text((70, yy + 16), "1) DELETE FROM musteri;", font=mono(44, True), fill=TEXT)
        d.text((70, yy + 72), "→ tablonun tamamı silindi", font=font("Bold", 38), fill=RED)
        y = yy + 130
    if R.visible(t, 2.6):
        yy = y + 20
        d.rounded_rectangle([40, yy, 1040, yy + 130], radius=22, fill=CARD, outline=MUTED, width=3)
        d.text((70, yy + 16), "2) WHERE id = 4;", font=mono(44, True), fill=TEXT)
        d.text((70, yy + 72), "→ near \"WHERE\": syntax error", font=font("Bold", 38), fill=YELLOW)
        y = yy + 130
    y = R.caption(d, t, "Hata geldi ama [silme çoktan olmuştu.]", y + 30, start=4.2, size=48, hl=YELLOW, weight="Bold")
    if R.visible(t, 6.0):
        d.text((60, y + 26), "SELECT COUNT(*) → 0", font=mono(50, True), fill=RED)
        d.text((60, y + 100), "4350 TL bakiye kaydı gitti", font=font("Black", 50), fill=RED)
    if R.visible(t, 7.0):
        fy = font("Black", 46)
        for i, (_, ad, _b) in enumerate(MUS):
            cx, cy = 40 + (i % 3) * 340, y + 200 + (i // 3) * 110
            d.rounded_rectangle([cx, cy, cx + 320, cy + 90], radius=22, fill=CARD, outline=RED, width=3)
            w = d.textlength(ad, font=fy)
            d.text((cx + 160 - w / 2, cy + 18), ad, font=fy, fill=MUTED)
            d.line([cx + 140 - w / 2, cy + 48, cx + 180 + w / 2, cy + 48], fill=RED, width=6)


def h_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=46, w=1000, title="sil.sql")
    if R.visible(t, 0.6):
        yy = y + 30 + R.rise(t, 0.6, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 170], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 22), "1 satır silindi", font=font("Black", 60), fill=GREEN)
        d.text((80, yy + 104), "Sadece Deniz gitti, 5 müşteri kaldı", font=font("Bold", 40), fill=MUTED)
    y = y + 30 + 170
    if R.visible(t, 1.8):
        yy = y + 30 + R.rise(t, 1.8, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: ; en sona.", font=font("Black", 60), fill=TEAL)
        d.text((80, yy + 108), "DELETE'ten önce SELECT.", font=font("Black", 60), fill=TEAL)
        d.text((80, yy + 196), "Aynı WHERE ile önce neyin gideceğine bak", font=font("Black", 38), fill=TEXT)
        if R.visible(t, 3.2):
            d.text((70, yy + 320), "Emin değilsen: BEGIN; ... ROLLBACK;", font=font("ExtraBold", 40),
                   fill=YELLOW)


def h_son(d, t):
    yy = 250
    d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 24), "Yarın #4:", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, yy + 102), "Aralık raporu 31'ini yuttu", font=font("Black", 52), fill=PINK)
    d.rounded_rectangle([80, yy + 176, 400, yy + 256], radius=40, fill=PINK)
    d.text((112, yy + 188), "+ Takip et", font=font("Black", 46), fill=BG)
    d.text((430, yy + 194), "Kopya kartı için kaydet", font=font("Bold", 34), fill=MUTED)
    y2 = 600
    d.text((70, y2), "6 müşteriden kaç kişi kalır?", font=font("Black", 56), fill=TEXT)
    code_box(d, (40, y2 + 90), ["DELETE FROM musteri", "WHERE id > 4;"], size=48, w=1000, title="sil.sql")
    yb = y2 + 400
    for i, (h, v) in enumerate([("A)", "4"), ("B)", "2")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 150], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 34), h + " " + v, font=font("Black", 66), fill=TEXT)
    pill(d, (70, yb + 180), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=50)


print(reel("reel_sql_hatasi_3_delete_noktali_virgul", zincir([(4.6, h_hook), (9.8, h_neden), (8.8, h_kart), (2.8, h_son)]),
           D, seed=263))
