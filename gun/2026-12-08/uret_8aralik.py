"""8 Aralık 2026 18:00 Reels (v5 koyu kod editörü + v6 "30 Günde SQL"): Gün 15/30 GROUP BY — GROUP BY unutuldu → tek satır (İstanbul | 6).
Kurallar: kanca 3 kısa satır punto ≥88 · yavaş tempo · 2,5. sn'den takip şeridi · ilk 1,5 sn hareket ·
etiketli yorum tetiği (5 Aralık) · 6 Aralık: DOĞRUSU = KAYDEDİLECEK KOPYA KARTI (≥4 sn, KAYDET etiketi ≥56, Kural kutusu ≥52, 'Mülakatta da sorulur' ≥40).
Doğrulama: sql_dogrula.py (çıktı sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-08/"
HOOK = [("Şehir başına", TEXT), ("müşteri saydım.", TEXT), ("Tek satır geldi.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT sehir, COUNT(*)", "FROM musteri;"]
QB = ["SELECT sehir, COUNT(*)", "FROM musteri", "GROUP BY sehir;"]
TABLO = [("Ayşe", "İstanbul"), ("Can", "Ankara"), ("Ece", "İstanbul"), ("Mert", "İzmir"), ("Deniz", "Ankara"), ("Selin", "İstanbul")]
DOGRU = [("Ankara", "2"), ("İstanbul", "3"), ("İzmir", "1")]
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


def s_hook(d, t):
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="musteri.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + lh + CS + 10
    # sarı vurgu: GROUP BY'ın olması gereken yer (FROM musteri; satırının sonu)
    x1 = 40 + 34
    x2 = 40 + 34 + d.textlength(QA[1], font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = x2 + 6
        d.rectangle([xe, ly - CS - 4, xe + 5, ly], fill=TEXT)
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    d.rounded_rectangle([40 + dx, y + 40, 1040 + dx, y + 194], radius=26, fill=CARD, outline=RED, width=3)
    d.text((80 + dx, y + 72), "Sonuç: İstanbul | 6", font=mono(64, True), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 240 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def s_neden(d, t):
    pill(d, (70, 250), "NEDEN?", fill=RED, size=46)
    y = table(d, (40, 350), ["ad", "sehir"], TABLO, [460, 540], size=44)
    y = R.caption(d, t, "GROUP BY yoksa [tablo] tek grup.", y + 36, start=0.4, size=56, hl=YELLOW, weight="ExtraBold")
    y = R.caption(d, t, "COUNT 6 satırı [birden] saydı.", y + 26, start=3.4, size=56, hl=YELLOW, weight="Bold")
    y = R.caption(d, t, "İstanbul ise [rastgele] bir satırdan.", y + 26, start=6.0, size=56, hl=PINK, weight="Bold")
    if R.visible(t, 7.6):
        d.text((70, y + 26), "(PostgreSQL ve MySQL'de bu sorgu hata verir.)", font=font("Bold", 38), fill=MUTED)


def s_kart(d, t):
    pill(d, (70, 240), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 370), QB, size=48, w=1000, title="musteri.sql")
    if R.visible(t, 0.5):
        y = table(d, (40, y + 30 + R.rise(t, 0.5, 30)), ["sehir", "COUNT(*)"], DOGRU, [560, 440], size=48, hl_col=GREEN)
    else:
        y = y + 30 + 4 * 76
    if R.visible(t, 1.4):
        yy = y + 30 + R.rise(t, 1.4, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 210], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: SELECT'teki sütunu", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 110), "GROUP BY'a da yaz.", font=font("Black", 56), fill=TEXT)
        if R.visible(t, 2.6):
            d.text((70, yy + 240), "Mülakatta da sorulur.", font=font("ExtraBold", 44), fill=YELLOW)


def s_son(d, t):
    yy = 300
    d.rounded_rectangle([40, yy, 1040, yy + 170], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 20), "30 Günde SQL · Gün 15/30", font=font("ExtraBold", 52), fill=TEXT)
    d.text((80, yy + 92), "Takip et, yarın Gün 16: HAVING", font=font("Black", 52), fill=TEAL)
    if R.visible(t, 0.6):
        y2 = 560 + R.rise(t, 0.6, 40)
        d.text((70, y2), "Soru:", font=font("Bold", 52), fill=MUTED)
        code_box(d, (40, y2 + 80), ["... GROUP BY ad;"], size=54, w=1000, title="musteri.sql")
        d.text((70, y2 + 330), "Kaç satır gelir?", font=font("Black", 72), fill=TEXT)
        pill(d, (70, y2 + 450), "Cevap + 1 arkadaş etiketle ↓", fill=PINK, size=50)


def seritli(fn, ofs):
    def g(d, t):
        fn(d, t)
        if ofs + t >= SERIT_T:
            serit(d)
    return g


sc = [(4.6, s_hook), (10.0, s_neden), (6.8, s_kart), (4.2, s_son)]
acc, sc2 = 0.0, []
for dur, fn in sc:
    sc2.append((dur, seritli(fn, acc)))
    acc += dur
print(reel("reel_30gun_sql_gun15_groupby", sc2, D, seed=115))
