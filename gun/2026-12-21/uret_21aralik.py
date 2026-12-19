"""21 Aralık 2026 (Pazartesi) 18:00 Gün 28/30 Tarih (v5 koyu kod editörü + v6 "30 Günde SQL").
Excel'den gelen tarih sütunu 'GG.AA.YYYY' metni; WHERE tarih >= '2026-12-01' harf harf kıyaslar ('0'/'1' < '2') → 0 satır.
Doğrusu: substr ile YYYY-AA-GG'ye çevirip kıyasla → Can, Ece, Deniz, Mert (4 satır).
18 Aralık 22:10 KARARI: yavaş tempo (kanca 4,6 · NEDEN 9,8 · DOĞRUSU 8,8 · son kart 2,8 = 26,0 sn), A/B şeridi YOK,
iş/para senaryosu, başlangıç seviyesi. Son kartta soru: tarih >= '2026-01-01' → A) 6 / B) 0 satır, cevap B.
Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-21/"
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


HOOK = [("Aralık siparişlerini", TEXT), ("listeledim.", TEXT), ("0 satır geldi.", PINK)]
print("fit_size Tarih:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT * FROM siparis", "WHERE tarih >= '2026-12-01';"]
QB = ["SELECT * FROM siparis", "WHERE substr(tarih, 7, 4) || '-' ||", "  substr(tarih, 4, 2) || '-' ||",
      "  substr(tarih, 1, 2) >= '2026-12-01';"]
SIP = [("Ali", "05.11.2026", 300), ("Ayşe", "14.11.2026", 450), ("Can", "03.12.2026", 250),
       ("Ece", "09.12.2026", 600), ("Deniz", "15.12.2026", 400), ("Mert", "18.12.2026", 350)]


def h_hook(d, t):
    pill(d, (70, 250), "GÜN 28/30 · TARİH", fill=CARD2, fg=MUTED, size=36)
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="rapor.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + lh + CS + 10
    x1 = 40 + 34 + d.textlength("WHERE tarih >= ", font=fm)
    x2 = x1 + d.textlength("'2026-12-01'", font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = 40 + 34 + d.textlength(QA[1], font=fm) + 6
        d.rectangle([xe, ly - CS - 4, xe + 5, ly], fill=TEXT)
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y + 40, 1040 + dx, y + 194], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80 + dx, y + 72), "Sonuç: 0 satır", font=mono(64, True), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 240 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    d.text((40, 320), "siparis (Excel'den aktarıldı)", font=font("Bold", 40), fill=MUTED)
    y1 = table(d, (40, 380), ["musteri", "tarih", "tutar"], SIP, [300, 440, 260], size=42,
               hl_rows=[2, 3, 4, 5] if R.visible(t, 3.0) else None, hl_col=RED)
    y = R.caption(d, t, "tarih [metin] olarak saklı.", y1 + 30, start=0.4, size=56, hl=YELLOW, weight="ExtraBold")
    y = R.caption(d, t, "Metin [harf harf] kıyaslanır.", y + 20, start=3.0, size=56, hl=YELLOW, weight="Bold")
    y = R.caption(d, t, "'0' ve '1', '2'den küçük.", y + 20, start=5.4, size=56, hl=PINK, weight="Bold")
    if R.visible(t, 7.4):
        d.text((70, y + 26), "'03.12.2026' < '2026-12-01'", font=mono(46, True), fill=RED)


def h_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=40, w=1000, title="rapor.sql")
    if R.visible(t, 0.6):
        yy = y + 30 + R.rise(t, 0.6, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 130], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 30), "Sonuç: 4 satır", font=mono(56, True), fill=GREEN)
        d.text((620, yy + 44), "Can, Ece, Deniz, Mert", font=font("Bold", 36), fill=MUTED)
    y = y + 30 + 130
    if R.visible(t, 1.8):
        yy = y + 30 + R.rise(t, 1.8, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: Tarihi YYYY-AA-GG", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 108), "biçiminde sakla.", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 190), "GG.AA.YYYY metin gibi kıyaslanır.", font=font("Black", 46), fill=TEXT)
        if R.visible(t, 3.2):
            d.text((70, yy + 320), "Excel'den veri alırken ilk bunu kontrol et.", font=font("ExtraBold", 40),
                   fill=YELLOW)


def h_son(d, t):
    yy = 250
    d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 24), "Her bölüm tek başına izlenir", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, yy + 102), "Gün 1'den başla → profil", font=font("Black", 52), fill=PINK)
    d.text((80, yy + 172), "TAKİP ET", font=font("Black", 52), fill=PINK)
    d.text((370, yy + 186), "Yarın Gün 29: UPDATE", font=font("Bold", 34), fill=MUTED)
    y2 = 600
    d.text((70, y2), "'2026-01-01' yazsam kaç satır?", font=font("Black", 56), fill=TEXT)
    code_box(d, (40, y2 + 90), ["SELECT * FROM siparis", "WHERE tarih >= '2026-01-01';"], size=44, w=1000,
             title="rapor.sql")
    yb = y2 + 390
    for i, (h, v) in enumerate([("A)", "6 satır"), ("B)", "0 satır")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 150], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 34), h + " " + v, font=font("Black", 66), fill=TEXT)
    pill(d, (70, yb + 190), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=50)


print(reel("reel_30gun_sql_gun28_tarih", zincir([(4.6, h_hook), (9.8, h_neden), (8.8, h_kart), (2.8, h_son)]),
           D, seed=128))
