"""11 Aralık 2026 18:00 Reels (v5 koyu kod editörü + v6 "30 Günde SQL"): Gün 18/30 LEFT JOIN + WHERE — sağ tablonun
koşulu WHERE'de olunca eşleşmeyen (NULL) satırlar düşer, LEFT JOIN INNER'a döner (5 yerine 2 satır); doğrusu koşulu ON'a (AND).
Tek kelime hatası: WHERE → AND. 7 Aralık NULL/eşleşmeyen veri açısı · 8 Aralık küçük rozet + 'Her bölüm tek başına izlenir'.
9 Aralık sabah TEK DEĞİŞİKLİK: yorum sorusu iki şıklı A/B, 'Yoruma sadece A ya da B yaz' (≥3 sn ekranda).
Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-11/"
HOOK = [("5 kişiyi", TEXT), ("izniyle listeledim.", TEXT), ("3'ü kayboldu.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT ad, gun FROM personel p", "LEFT JOIN izin i ON i.pid = p.pid", "WHERE yil = 2026;"]
QB = ["SELECT ad, gun FROM personel p", "LEFT JOIN izin i ON i.pid = p.pid", "AND yil = 2026;"]
ARA = [("Selin", 2026, 5), ("Burak", 2025, 3), ("Deniz", 2026, 2), ("Kaan", "NULL", "NULL"), ("Elif", "NULL", "NULL")]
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


def s_hook(d, t):
    pill(d, (70, 250), "GÜN 18/30 · LEFT JOIN + WHERE", fill=CARD2, fg=MUTED, size=36)
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="rapor.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + 2 * lh + CS + 10
    x1 = 40 + 34
    x2 = x1 + d.textlength("WHERE", font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = 40 + 34 + d.textlength(QA[2], font=fm) + 6
        d.rectangle([xe, ly - CS - 4, xe + 5, ly], fill=TEXT)
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y + 40, 1040 + dx, y + 194], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80 + dx, y + 72), "Sonuç: 2 satır", font=mono(64, True), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 240 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def s_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    d.text((40, 320), "LEFT JOIN sonrası, WHERE'den önce:", font=font("Bold", 38), fill=MUTED)
    y1 = table(d, (40, 380), ["ad", "yil", "gun"], ARA, [360, 330, 310], size=42,
               hl_rows=[1, 3, 4] if R.visible(t, 3.2) else None, hl_col=RED)
    y = R.caption(d, t, "LEFT JOIN [5 kişiyi] getirdi.", y1 + 30, start=0.4, size=56, hl=YELLOW, weight="ExtraBold")
    y = R.caption(d, t, "WHERE yil = 2026, [NULL] satırları da attı.", y + 22, start=3.2, size=56, hl=YELLOW, weight="Bold")
    y = R.caption(d, t, "LEFT JOIN sessizce [INNER JOIN] oldu.", y + 22, start=5.8, size=56, hl=PINK, weight="Bold")
    if R.visible(t, 7.6):
        d.text((70, y + 22), "(Ne hata verdi ne uyarı.)", font=font("Bold", 40), fill=MUTED)


def s_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=CS, w=1000, title="rapor.sql")
    if R.visible(t, 0.5):
        yy = y + 30 + R.rise(t, 0.5, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 190], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 28), "Sonuç: 5 satır", font=mono(56, True), fill=GREEN)
        d.text((80, yy + 112), "Burak, Kaan, Elif: gun NULL", font=font("Bold", 40), fill=MUTED)
    y = y + 30 + 190
    if R.visible(t, 1.4):
        yy = y + 30 + R.rise(t, 1.4, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: Sağ tablo koşulu", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 108), "WHERE'e değil ON'a yazılır.", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 190), "Yoksa LEFT JOIN, INNER olur.", font=font("Black", 52), fill=TEXT)
        if R.visible(t, 2.6):
            d.text((70, yy + 320), "Mülakatta da sorulur.", font=font("ExtraBold", 44), fill=YELLOW)


def s_son(d, t):
    yy = 230
    d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 24), "Her bölüm tek başına izlenir", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, yy + 102), "Gün 1'den başla → profil", font=font("Black", 52), fill=PINK)
    d.text((80, yy + 172), "TAKİP ET", font=font("Black", 52), fill=PINK)
    d.text((370, yy + 186), "Yarın Gün 19: UNION", font=font("Bold", 34), fill=MUTED)
    if R.visible(t, 0.6):
        y2 = 570 + R.rise(t, 0.6, 40)
        d.text((70, y2), "Kimin izni hiç yok?", font=font("Black", 60), fill=TEXT)
        code_box(d, (40, y2 + 90), ["... LEFT JOIN izin i ON i.pid = p.pid", "WHERE i.pid IS NULL;"], size=42, w=1000,
                 title="rapor.sql")
        yb = y2 + 400
        for i, (h, v) in enumerate([("A)", "0 satır"), ("B)", "2 satır")]):
            x = 40 + i * 510
            d.rounded_rectangle([x, yb, x + 490, yb + 150], radius=26, fill=CARD2, outline=YELLOW, width=3)
            d.text((x + 34, yb + 34), h + " " + v, font=font("Black", 66), fill=TEXT)
        pill(d, (70, yb + 190), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=50)


def seritli(fn, ofs):
    def g(d, t):
        fn(d, t)
        if ofs + t >= SERIT_T:
            serit(d)
    return g


sc = [(5.0, s_hook), (10.0, s_neden), (6.6, s_kart), (4.6, s_son)]
acc, sc2 = 0.0, []
for dur, fn in sc:
    sc2.append((dur, seritli(fn, acc)))
    acc += dur
print(reel("reel_30gun_sql_gun18_leftjoin_where", sc2, D, seed=118))
