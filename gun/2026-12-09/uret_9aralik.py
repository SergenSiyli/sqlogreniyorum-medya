"""9 Aralık 2026 18:00 Reels (v5 koyu kod editörü + v6 "30 Günde SQL"): Gün 16/30 HAVING — AVG NULL'ları atlar → HAVING 0 satır.
7 Aralık sabah nöbeti TEK DEĞİŞİKLİK: hata = NULL'un sessizce atlanması. Kurallar: kanca 3 kısa satır punto ≥88 · yavaş tempo ·
2,5. sn'den takip şeridi · ilk 1,5 sn hareket · etiketli yorum tetiği · kopya kartı. Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-09/"
HOOK = [("Ortalaması 50 altı", TEXT), ("sınıfları aradım.", TEXT), ("0 satır geldi.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["... GROUP BY sinif", "HAVING AVG(puan) < 50;"]
QB = ["SELECT sinif FROM sinav", "GROUP BY sinif", "HAVING", "AVG(COALESCE(puan, 0)) < 50;"]
TABLO = [("Ali", "A", 40), ("Ayşe", "A", 60), ("Can", "A", 65), ("Ece", "B", 90), ("Mert", "B", None),
         ("Deniz", "B", None), ("Selin", "C", 70), ("Emre", "C", 60), ("Zeynep", "C", None)]
SERIT_T = 2.5
CS = 54


def serit(d):
    d.rounded_rectangle([40, 1560, 1040, 1660], radius=30, fill=TEXT)
    f1, f2 = font("ExtraBold", 44), font("Black", 46)
    a, b = "Her gün 1 SQL hatası · 18:00 · ", "TAKİP ET"
    wa, wb = d.textlength(a, font=f1), d.textlength(b, font=f2)
    x = 540 - (wa + wb) / 2
    d.text((x, 1584), a, font=f1, fill=BG)
    d.text((x + wa, 1582), b, font=f2, fill=PINK)


def s_hook(d, t):
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="sinav.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + lh + CS + 10
    # sarı vurgu: NULL'u atlayan AVG(puan)
    x1 = 40 + 34 + d.textlength("HAVING ", font=fm)
    x2 = x1 + d.textlength("AVG(puan)", font=fm)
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


def s_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    y = table(d, (40, 320), ["ad", "sinif", "puan"], TABLO, [400, 280, 320], size=40)
    y = R.caption(d, t, "AVG [NULL'ları] atlar.", y + 30, start=0.4, size=56, hl=YELLOW, weight="ExtraBold")
    y = R.caption(d, t, "B'nin ortalaması [90] çıktı.", y + 22, start=3.2, size=56, hl=YELLOW, weight="Bold")
    y = R.caption(d, t, "Girmeyen 2 kişi [yok sayıldı].", y + 22, start=5.8, size=56, hl=PINK, weight="Bold")
    if R.visible(t, 7.6):
        d.text((70, y + 22), "(Okul kuralı: sınava girmeyen = 0 puan)", font=font("Bold", 38), fill=MUTED)


def s_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=48, w=1000, title="sinav.sql")
    if R.visible(t, 0.5):
        yy = y + 30 + R.rise(t, 0.5, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 130], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 30), "Sonuç: B (30), C (43,3)", font=mono(56, True), fill=GREEN)
    y = y + 30 + 130
    if R.visible(t, 1.4):
        yy = y + 30 + R.rise(t, 1.4, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: AVG ve HAVING", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 108), "NULL'u görmez.", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 190), "0 saymak için COALESCE.", font=font("Black", 56), fill=TEXT)
        if R.visible(t, 2.6):
            d.text((70, yy + 320), "Mülakatta da sorulur.", font=font("ExtraBold", 44), fill=YELLOW)


def s_son(d, t):
    yy = 300
    d.rounded_rectangle([40, yy, 1040, yy + 170], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 20), "30 Günde SQL · Gün 16/30", font=font("ExtraBold", 52), fill=TEXT)
    d.text((80, yy + 92), "Takip et, yarın Gün 17: JOIN", font=font("Black", 52), fill=TEAL)
    if R.visible(t, 0.6):
        y2 = 560 + R.rise(t, 0.6, 40)
        d.text((70, y2), "Soru:", font=font("Bold", 52), fill=MUTED)
        code_box(d, (40, y2 + 80), ["HAVING AVG(puan) < 60;"], size=54, w=1000, title="sinav.sql")
        d.text((70, y2 + 330), "Kaç sınıf gelir?", font=font("Black", 72), fill=TEXT)
        pill(d, (70, y2 + 450), "Cevap + 1 arkadaş etiketle ↓", fill=PINK, size=50)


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
print(reel("reel_30gun_sql_gun16_having", sc2, D, seed=116))
