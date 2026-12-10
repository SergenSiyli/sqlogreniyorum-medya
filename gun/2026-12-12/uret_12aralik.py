"""12 Aralık 2026 Reels (v5 koyu kod editörü + v6 "30 Günde SQL").
18:00 Gün 19/30 UNION — iki ayın siparişleri UNION ile birleşince aynı (musteri, tutar) satırları sessizce silinir
(6 yerine 4 satır, ciro 1.400 yerine 1.050); doğrusu UNION ALL. A/B yorum sorusu (9 Aralık), kopya kartı, küçük rozet.
12:30 (10 Aralık sabah TEK DEĞİŞİKLİK) "NULL'un sessizce sakladığı 4 hata" derleme + NULL kopya kartı, seri etiketi yok.
Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-12/"
SERIT_T = 2.5
CS = 46
HANGI = sys.argv[1] if len(sys.argv) > 1 else "hepsi"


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


# ====================================================================== 18:00 Gün 19 UNION
HOOK = [("Ocak ve Şubat'ı", TEXT), ("birleştirdim.", TEXT), ("2 sipariş kayboldu.", PINK)]
print("fit_size UNION:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT musteri, tutar FROM ocak", "UNION", "SELECT musteri, tutar FROM subat;"]
QB = ["SELECT musteri, tutar FROM ocak", "UNION ALL", "SELECT musteri, tutar FROM subat;"]
TUM = [("ocak", "Ali", 100), ("ocak", "Ece", 250), ("ocak", "Can", 400),
       ("subat", "Ali", 100), ("subat", "Mert", 300), ("subat", "Ece", 250)]


def u_hook(d, t):
    pill(d, (70, 250), "GÜN 19/30 · UNION", fill=CARD2, fg=MUTED, size=36)
    y = hook_title(d, HOOK, 370, 92)
    y0 = y + 40
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="rapor.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + 1 * lh + CS + 10
    x1 = 40 + 34
    x2 = x1 + d.textlength("UNION", font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = x2 + 6
        d.rectangle([xe, ly - CS - 4, xe + 5, ly], fill=TEXT)
    y = sallanan_sonuc(d, t, y + 40, "Sonuç: 4 satır")
    if R.visible(t, 1.4):
        text_block(d, (70, y + 46 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def u_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    d.text((40, 320), "İki ayın tüm siparişleri (6 satır):", font=font("Bold", 38), fill=MUTED)
    y1 = table(d, (40, 380), ["ay", "musteri", "tutar"], TUM, [300, 380, 320], size=42,
               hl_rows=[3, 5] if R.visible(t, 3.0) else None, hl_col=RED)
    y = R.caption(d, t, "Ali ve Ece [iki ayda da] aynı tutarı ödedi.", y1 + 30, start=0.4, size=54, hl=YELLOW,
                  weight="ExtraBold")
    y = R.caption(d, t, "UNION aynı satırı [tek sayar], ikincisini siler.", y + 22, start=3.0, size=54, hl=YELLOW,
                  weight="Bold")
    y = R.caption(d, t, "Ciro 1.400 TL yerine [1.050 TL].", y + 22, start=5.6, size=54, hl=PINK, weight="Bold")
    if R.visible(t, 7.4):
        d.text((70, y + 22), "(Ne hata verdi ne uyarı.)", font=font("Bold", 40), fill=MUTED)


def u_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=CS, w=1000, title="rapor.sql")
    if R.visible(t, 0.5):
        yy = y + 30 + R.rise(t, 0.5, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 190], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 28), "Sonuç: 6 satır", font=mono(56, True), fill=GREEN)
        d.text((80, yy + 112), "Ciro: 1.400 TL, eksik yok", font=font("Bold", 40), fill=MUTED)
    y = y + 30 + 190
    if R.visible(t, 1.4):
        yy = y + 30 + R.rise(t, 1.4, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: UNION tekrarı siler.", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 108), "Hepsi lazımsa UNION ALL.", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 190), "Üstelik daha hızlı çalışır.", font=font("Black", 52), fill=TEXT)
        if R.visible(t, 2.6):
            d.text((70, yy + 320), "Mülakatta da sorulur.", font=font("ExtraBold", 44), fill=YELLOW)


def u_son(d, t):
    yy = 230
    d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=3)
    d.text((80, yy + 24), "Her bölüm tek başına izlenir", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, yy + 102), "Gün 1'den başla → profil", font=font("Black", 52), fill=PINK)
    d.text((80, yy + 172), "TAKİP ET", font=font("Black", 52), fill=PINK)
    d.text((370, yy + 186), "Yarın Gün 20: NOT IN", font=font("Bold", 34), fill=MUTED)
    if R.visible(t, 0.6):
        y2 = 570 + R.rise(t, 0.6, 40)
        d.text((70, y2), "Kaç farklı müşteri döner?", font=font("Black", 60), fill=TEXT)
        code_box(d, (40, y2 + 90), ["SELECT musteri FROM ocak", "UNION SELECT musteri FROM subat;"], size=42,
                 w=1000, title="rapor.sql")
        yb = y2 + 400
        for i, (h, v) in enumerate([("A)", "4 satır"), ("B)", "6 satır")]):
            x = 40 + i * 510
            d.rounded_rectangle([x, yb, x + 490, yb + 150], radius=26, fill=CARD2, outline=YELLOW, width=3)
            d.text((x + 34, yb + 34), h + " " + v, font=font("Black", 66), fill=TEXT)
        pill(d, (70, yb + 190), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=50)


# ====================================================================== 12:30 NULL derleme
HOOK2 = [("SQL bu 4 hatayı", TEXT), ("sana söylemez.", TEXT), ("Hepsi NULL.", PINK)]
print("fit_size NULL:", v5_ortak._ns["fit_size"](HOOK2, 92))
HATALAR = [
    ("1/4", "Telefonu boş olanlar", ["SELECT ad FROM kisi", "WHERE tel = NULL;"], "Sonuç: 0 satır",
     "WHERE tel IS NULL → 2 satır"),
    ("2/4", "Takip no'su olmayan kargolar", ["SELECT COUNT(takip) FROM kargo", "WHERE takip IS NULL;"],
     "Sonuç: 0", "COUNT(*) → 3"),
    ("3/4", "Aralık satış ortalaması", ["SELECT AVG(tutar) FROM satis", "WHERE tarih = '2026-12';"],
     "Sonuç: NULL", "LIKE '2026-12%' → 500"),
    ("4/4", "Ödev ortalaması (Can teslim etmedi)", ["SELECT AVG(puan) FROM odev;"], "Sonuç: 60",
     "AVG(COALESCE(puan, 0)) → 40"),
]


def hata_blok(d, t, y, i, ilk=False):
    no, baslik, kod, yanlis, dogru = HATALAR[i]
    pill(d, (70, y), "HATA " + no, fill=RED, size=44)
    d.text((70, y + 82), baslik, font=font("ExtraBold", 50), fill=TEXT)
    y = code_box(d, (40, y + 165), kod, size=CS, w=1000, title="rapor.sql")
    y = sallanan_sonuc(d, t, y + 30, yanlis, t0=0.9 if ilk else 0.3)
    td = 2.2 if ilk else 1.4
    if R.visible(t, td):
        yy = y + 26 + R.rise(t, td, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 140], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 22), "Doğrusu:", font=font("Bold", 36), fill=GREEN)
        d.text((80, yy + 70), dogru, font=mono(44, True), fill=GREEN)


def n_hook(d, t):
    y = hook_title(d, HOOK2, 250, 92)
    hata_blok(d, t, y + 40, 0, ilk=True)


def n_hata(i):
    def s(d, t):
        hata_blok(d, t, 330, i)
    return s


def n_kart(d, t):
    pill(d, (70, 230), "KAYDET · NULL kopya kartı", fill=YELLOW, size=56)
    kur = [("1", "= NULL değil, IS NULL yaz."), ("2", "COUNT(sütun) NULL saymaz."), ("3", "Eşleşme yoksa AVG NULL."),
           ("4", "AVG NULL'u yok sayar.")]
    y = 360
    for k, (n, m) in enumerate(kur):
        if R.visible(t, 0.2 + 0.35 * k):
            yy = y + R.rise(t, 0.2 + 0.35 * k, 30)
            d.rounded_rectangle([40, yy, 1040, yy + 170], radius=26, fill=CARD, outline=TEAL, width=3)
            d.text((80, yy + 46), n, font=font("Black", 66), fill=YELLOW)
            d.text((160, yy + 52), m, font=font("Black", 54), fill=TEXT)
        y += 200
    if R.visible(t, 1.8):
        d.text((70, y + 10), "0 saymak için: COALESCE(sütun, 0)", font=font("ExtraBold", 48), fill=TEAL)
    if R.visible(t, 2.4):
        pill(d, (70, y + 100), "Her biri ayrı bölüm → profil · TAKİP ET", fill=PINK, size=46)


if HANGI in ("hepsi", "union"):
    print(reel("reel_30gun_sql_gun19_union", zincir([(5.0, u_hook), (10.0, u_neden), (6.6, u_kart), (4.6, u_son)]),
               D, seed=119))
if HANGI in ("hepsi", "null"):
    print(reel("reel_null_4hata_derleme", zincir([(4.6, n_hook), (3.8, n_hata(1)), (3.8, n_hata(2)),
                                                  (3.8, n_hata(3)), (5.6, n_kart)]), D, seed=1230))
