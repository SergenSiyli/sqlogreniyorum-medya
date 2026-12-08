"""10 Aralık 2026 18:00 Reels (v5 koyu kod editörü + v6 "30 Günde SQL"): Gün 17/30 JOIN — INNER JOIN siparişi olmayan
müşteriyi sessizce düşürür (5 yerine 3 satır); doğrusu LEFT JOIN. 7 Aralık kuralı: NULL/eşleşmeyen veri açısı.
8 Aralık sabah TEK DEĞİŞİKLİK: seri etiketi küçük rozet (≤40), son kart 'Her bölüm tek başına izlenir' + 'Gün 1'den başla'.
Sürenler: kanca 3 kısa satır ≥88 · ilk 1,5 sn hareket · 2,5. sn takip şeridi · yavaş tempo · kopya kartı · etiketli yorum.
Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-10/"
HOOK = [("5 müşteriyi", TEXT), ("tutarıyla listeledim.", TEXT), ("2'si kayboldu.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT ad, tutar FROM musteri", "JOIN siparis USING (mid);"]
QB = ["SELECT ad, tutar FROM musteri", "LEFT JOIN siparis USING (mid);"]
MUS = [(1, "Ali"), (2, "Ayşe"), (3, "Can"), (4, "Ece"), (5, "Mert")]
SIP = [(1, 250), (2, 400), (4, 150)]
SERIT_T = 2.5
CS = 52


def serit(d):
    d.rounded_rectangle([40, 1560, 1040, 1660], radius=30, fill=TEXT)
    f1, f2 = font("ExtraBold", 44), font("Black", 46)
    a, b = "Her gün 1 SQL hatası · 18:00 · ", "TAKİP ET"
    wa, wb = d.textlength(a, font=f1), d.textlength(b, font=f2)
    x = 540 - (wa + wb) / 2
    d.text((x, 1584), a, font=f1, fill=BG)
    d.text((x + wa, 1582), b, font=f2, fill=PINK)


def s_hook(d, t):
    pill(d, (70, 250), "GÜN 17/30 · JOIN", fill=CARD2, fg=MUTED, size=36)
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="rapor.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + lh + CS + 10
    # sarı vurgu: eşleşmeyeni atan JOIN
    x1 = 40 + 34
    x2 = x1 + d.textlength("JOIN", font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = 40 + 34 + d.textlength(QA[1], font=fm) + 6
        d.rectangle([xe, ly - CS - 4, xe + 5, ly], fill=TEXT)
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y + 40, 1040 + dx, y + 194], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80 + dx, y + 72), "Sonuç: 3 satır", font=mono(64, True), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 240 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def s_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    d.text((40, 320), "musteri", font=mono(38, True), fill=MUTED)
    d.text((580, 320), "siparis", font=mono(38, True), fill=MUTED)
    y1 = table(d, (40, 380), ["mid", "ad"], MUS, [170, 300], size=40,
               hl_rows=[2, 4] if R.visible(t, 3.2) else None, hl_col=RED)
    table(d, (580, 380), ["mid", "tutar"], SIP, [170, 290], size=40)
    y = R.caption(d, t, "JOIN yalnız [eşleşenleri] getirir.", y1 + 30, start=0.4, size=56, hl=YELLOW, weight="ExtraBold")
    y = R.caption(d, t, "Can ve Mert'in [siparişi yok].", y + 22, start=3.2, size=56, hl=YELLOW, weight="Bold")
    y = R.caption(d, t, "Rapordan [sessizce] düştüler.", y + 22, start=5.8, size=56, hl=PINK, weight="Bold")
    if R.visible(t, 7.6):
        d.text((70, y + 22), "(Ne hata verdi ne uyarı.)", font=font("Bold", 40), fill=MUTED)


def s_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=48, w=1000, title="rapor.sql")
    if R.visible(t, 0.5):
        yy = y + 30 + R.rise(t, 0.5, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 130], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 30), "Sonuç: 5 satır", font=mono(56, True), fill=GREEN)
        d.text((620, yy + 42), "Can, Mert: NULL", font=font("Bold", 40), fill=MUTED)
    y = y + 30 + 130
    if R.visible(t, 1.4):
        yy = y + 30 + R.rise(t, 1.4, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: JOIN eşleşmeyeni", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 108), "sessizce atar.", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 190), "Hepsi lazımsa LEFT JOIN.", font=font("Black", 56), fill=TEXT)
        if R.visible(t, 2.6):
            d.text((70, yy + 320), "Mülakatta da sorulur.", font=font("ExtraBold", 44), fill=YELLOW)


def s_son(d, t):
    yy = 250
    d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 24), "Her bölüm tek başına izlenir", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, yy + 102), "Gün 1'den başla → profil", font=font("Black", 52), fill=PINK)
    d.text((80, yy + 172), "TAKİP ET", font=font("Black", 52), fill=PINK)
    d.text((370, yy + 186), "Yarın Gün 18: LEFT JOIN + WHERE", font=font("Bold", 34), fill=MUTED)
    if R.visible(t, 0.6):
        y2 = 600 + R.rise(t, 0.6, 40)
        d.text((70, y2), "Soru:", font=font("Bold", 52), fill=MUTED)
        code_box(d, (40, y2 + 80), ["... LEFT JOIN siparis", "USING (mid) WHERE tutar IS NULL;"], size=48, w=1000,
                 title="rapor.sql")
        d.text((70, y2 + 380), "Kaç satır gelir?", font=font("Black", 72), fill=TEXT)
        pill(d, (70, y2 + 500), "Cevap + 1 arkadaş etiketle ↓", fill=PINK, size=50)


def seritli(fn, ofs):
    def g(d, t):
        fn(d, t)
        if ofs + t >= SERIT_T:
            serit(d)
    return g


sc = [(5.0, s_hook), (10.0, s_neden), (6.8, s_kart), (4.2, s_son)]
acc, sc2 = 0.0, []
for dur, fn in sc:
    sc2.append((dur, seritli(fn, acc)))
    acc += dur
print(reel("reel_30gun_sql_gun17_join", sc2, D, seed=117))
