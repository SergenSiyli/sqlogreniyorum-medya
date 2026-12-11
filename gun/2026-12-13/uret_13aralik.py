"""13 Aralık 2026 18:00 Gün 20/30 NOT IN (v5 koyu kod editörü + v6 "30 Günde SQL").
Alt sorguda tek NULL varken NOT IN → 0 satır; doğrusu alt sorguya WHERE mid IS NOT NULL (ya da NOT EXISTS) → Burak, Deniz, Efe.
11 Aralık TEK DEĞİŞİKLİK: toplam ≤16 sn (kanca 3,5 · NEDEN 2,5 · kopya kartı 5,5 · A/B 4,5), ayrı seri kartı yok.
A/B: IN (SELECT mid FROM siparis) → A) 2 satır (doğru) / B) 0 satır. Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-13/"
SERIT_T = 2.5
CS = 46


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


def sallanan_sonuc(d, t, y, metin, renk=RED, t0=0.9, size=64):
    dx = int(8 * math.sin((t - t0) * 2 * math.pi / 0.1)) if t0 <= t <= t0 + 0.3 else 0
    d.rounded_rectangle([40 + dx, y, 1040 + dx, y + 154], radius=26, fill=CARD, outline=renk, width=3)
    d.text((80 + dx, y + 32), metin, font=mono(size, True), fill=renk)
    return y + 154


HOOK = [("Hiç sipariş vermeyen", TEXT), ("müşterileri aradım.", TEXT), ("0 satır geldi.", PINK)]
print("fit_size NOT IN:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT ad FROM musteri", "WHERE mid NOT IN (", "  SELECT mid FROM siparis);"]
QB = ["SELECT ad FROM musteri", "WHERE mid NOT IN (", "  SELECT mid FROM siparis", "  WHERE mid IS NOT NULL);"]


def h_hook(d, t):
    pill(d, (70, 250), "GÜN 20/30 · NOT IN", fill=CARD2, fg=MUTED, size=36)
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="rapor.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + 1 * lh + CS + 10
    x1 = 40 + 34 + d.textlength("WHERE mid ", font=fm)
    x2 = x1 + d.textlength("NOT IN", font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = x2 + 6
        d.rectangle([xe, ly - CS - 4, xe + 5, ly], fill=TEXT)
    y = sallanan_sonuc(d, t, y + 40, "Sonuç: 0 satır")
    if R.visible(t, 1.4):
        text_block(d, (70, y + 46 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def h_neden(d, t):
    pill(d, (70, 250), "NEDEN?", fill=RED, size=46)
    d.text((40, 350), "siparis tablosu:", font=font("Bold", 40), fill=MUTED)
    y1 = table(d, (40, 410), ["sid", "mid"], [(101, 1), (102, 3), (103, "NULL")], [500, 500], size=46,
               hl_rows=[2], hl_col=RED)
    y = R.caption(d, t, "Listede [tek NULL] varsa", y1 + 50, start=0.2, size=64, hl=YELLOW, weight="Black")
    R.caption(d, t, "NOT IN [hiçbir satır] getirmez.", y + 20, start=0.2, size=64, hl=PINK, weight="Black")


def h_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=CS, w=1000, title="rapor.sql")
    if R.visible(t, 0.4):
        yy = y + 30 + R.rise(t, 0.4, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 140], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 34), "Burak, Deniz, Efe", font=mono(58, True), fill=GREEN)
    y = y + 30 + 140
    if R.visible(t, 1.0):
        yy = y + 30 + R.rise(t, 1.0, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: NOT IN listesinde", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 106), "NULL varsa sonuç boş.", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 190), "IS NOT NULL ya da NOT EXISTS.", font=font("Black", 50), fill=TEXT)
        if R.visible(t, 2.0):
            d.text((70, yy + 316), "Mülakatta da sorulur.", font=font("ExtraBold", 44), fill=YELLOW)


def h_ab(d, t):
    y2 = 250
    d.text((70, y2), "IN yazsam kaç satır döner?", font=font("Black", 60), fill=TEXT)
    code_box(d, (40, y2 + 100), ["SELECT ad FROM musteri WHERE mid", "IN (SELECT mid FROM siparis);"], size=42,
             w=1000, title="rapor.sql")
    yb = y2 + 420
    for i, (h, v) in enumerate([("A)", "2 satır"), ("B)", "0 satır")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 150], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 34), h + " " + v, font=font("Black", 66), fill=TEXT)
    pill(d, (70, yb + 190), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=50)
    d.text((70, yb + 310), "Her bölüm tek başına · profil · TAKİP ET", font=font("ExtraBold", 40), fill=MUTED)
    d.text((70, yb + 370), "Yarın Gün 21: EXISTS", font=font("Bold", 36), fill=MUTED)


print(reel("reel_30gun_sql_gun20_notin", zincir([(3.5, h_hook), (2.5, h_neden), (5.5, h_kart), (4.5, h_ab)]),
           D, seed=120))
