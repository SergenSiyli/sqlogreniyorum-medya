"""20 Aralık 2026 (Pazar) Reels (v5 koyu kod editörü + v6 "30 Günde SQL").
18:00 Gün 27/30 LAG — WHERE pencere fonksiyonundan önce çalışır: WHERE ay = '2026-12' ile LAG yalnız Aralık'ı görür
→ artis NULL. Doğrusu: önce alt sorguda LAG, sonra filtre → 1500. 16 Aralık iş/para (aylık ciro), 15 Aralık kayıp-sonuç
kancası, 11 Aralık ≤16 sn (3,5/2,5/5,5/4,5), 17 Aralık: A/B şeridi YOK, A/B yalnız son kartta.
A/B: doğrusunda ay = '2026-09' → A) NULL (doğru) / B) 4000.
12:30 (18 Aralık sabah TEK DEĞİŞİKLİK) "Raporundan sessizce veri silen 4 SQL hatası" derleme + "KAYDET · 4 kural",
12 Aralık kalıbı, yeni iş tabloları, seri etiketi yok.
Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2026-12-20/"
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


# ====================================================================== 18:00 Gün 27 LAG
HOOK = [("Aralık cirosunun", TEXT), ("artışını hesapladım.", TEXT), ("NULL geldi.", PINK)]
print("fit_size LAG:", v5_ortak._ns["fit_size"](HOOK, 92))
QA = ["SELECT ay, tutar - LAG(tutar)", "  OVER (ORDER BY ay) AS artis", "FROM ciro", "WHERE ay = '2026-12';"]
QB = ["SELECT * FROM (", "  SELECT ay, tutar - LAG(tutar)", "    OVER (ORDER BY ay) AS artis",
      "  FROM ciro) WHERE ay = '2026-12';"]
QC = QB[:3] + ["  FROM ciro) WHERE ay = '2026-09';"]


def l_hook(d, t):
    pill(d, (70, 230), "GÜN 27/30 · LAG", fill=CARD2, fg=MUTED, size=36)
    y = hook_title(d, HOOK, 340, 92)
    y0 = y + 34
    y = code_box(d, (40, y0), QA, size=CS, w=1000, title="ciro.sql")
    fm = mono(CS)
    lh = int(CS * 1.5)
    ly = y0 + 34 + 56 + 3 * lh + CS + 10
    x1 = 40 + 34
    x2 = x1 + d.textlength("WHERE ay = '2026-12'", font=fm)
    p = min(max((t - 0.1) / 0.6, 0), 1)
    if p > 0:
        d.rectangle([x1, ly, x1 + (x2 - x1) * p, ly + 7], fill=YELLOW)
    if t < 1.6 and int(t * 4) % 2 == 0:
        xe = x2 + 6
        d.rectangle([xe, ly - CS - 4, xe + 5, ly], fill=TEXT)
    y = sallanan_sonuc(d, t, y + 34, "2026-12 · artis: NULL", size=60)
    if R.visible(t, 1.4):
        text_block(d, (70, y + 40 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 104), fill=TEXT, max_w=940)


def l_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    d.text((40, 330), "WHERE önce çalışır. LAG'in gördüğü:", font=font("Bold", 40), fill=MUTED)
    y1 = table(d, (40, 390), ["ay", "tutar", "LAG"],
               [("2026-09", "—", ""), ("2026-10", "—", ""), ("2026-11", "—", ""), ("2026-12", 6000, "NULL")],
               [360, 320, 320], size=44, hl_rows=[3], hl_col=RED)
    y = R.caption(d, t, "Eylül-Kasım [filtrede] [silindi]", y1 + 40, start=0.2, size=60, hl=YELLOW, weight="Black")
    R.caption(d, t, "Önceki ay yok → [NULL]", y + 12, start=0.2, size=60, hl=PINK, weight="Black")


def l_kart(d, t):
    pill(d, (70, 230), "KAYDET · Kopya kartı", fill=YELLOW, size=56)
    y = code_box(d, (40, 350), QB, size=44, w=1000, title="ciro.sql")
    if R.visible(t, 0.4):
        yy = y + 26 + R.rise(t, 0.4, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 110], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 30), "2026-12 · artis: 1500", font=mono(40, True), fill=GREEN)
    y = y + 26 + 110
    if R.visible(t, 1.0):
        yy = y + 26 + R.rise(t, 1.0, 40)
        d.rounded_rectangle([40, yy, 1040, yy + 290], radius=26, fill=CARD, outline=TEAL, width=4)
        d.text((80, yy + 26), "Kural: Önce LAG,", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 106), "sonra filtre.", font=font("Black", 56), fill=TEAL)
        d.text((80, yy + 190), "WHERE pencereden önce çalışır.", font=font("Black", 46), fill=TEXT)


def l_ab(d, t):
    y2 = 250
    d.text((70, y2), "ay = '2026-09' yazsam?", font=font("Black", 60), fill=TEXT)
    code_box(d, (40, y2 + 100), QC, size=42, w=1000, title="ciro.sql")
    yb = y2 + 560
    for i, (h, v) in enumerate([("A)", "NULL"), ("B)", "4000")]):
        x = 40 + i * 510
        d.rounded_rectangle([x, yb, x + 490, yb + 150], radius=26, fill=CARD2, outline=YELLOW, width=3)
        d.text((x + 34, yb + 34), h + " " + v, font=font("Black", 60), fill=TEXT)
    pill(d, (70, yb + 180), "Yoruma sadece A ya da B yaz ↓", fill=PINK, size=50)
    d.text((70, 1270), "Her bölüm tek başına · profil · TAKİP ET", font=font("ExtraBold", 40), fill=MUTED)
    d.text((70, 1330), "Yarın Gün 28: Tarih", font=font("Bold", 36), fill=MUTED)


# ====================================================================== 12:30 derleme
HOOK2 = [("Raporun eksik", TEXT), ("ve SQL hata vermedi.", TEXT), ("4 sebebi var.", PINK)]
print("fit_size derleme:", v5_ortak._ns["fit_size"](HOOK2, 92))
HC = 44
HATALAR = [
    ("1/4", "Hiç sipariş vermeyen müşteriler",
     ["SELECT ad FROM musteri", "WHERE id NOT IN", "  (SELECT mid FROM siparis);"],
     "Sonuç: 0 satır", "NOT EXISTS → Can, Mert"),
    ("2/4", "Tüm müşteriler + Aralık siparişi",
     ["SELECT ad, tutar FROM musteri m", "LEFT JOIN siparis s ON s.mid=m.id", "WHERE s.ay = '2026-12';"],
     "4 müşteriden 2'si kayboldu", "ay filtresini ON'a taşı → 4"),
    ("3/4", "Kasım cirosu (saatli tarih)",
     ["SELECT SUM(tutar) FROM satis", "WHERE tarih <= '2026-11-30';"],
     "Sonuç: 2100 (30'u yok)", "tarih < '2026-12-01' → 3800"),
    ("4/4", "Kesilmemiş faturalar",
     ["SELECT no FROM fatura", "WHERE kesildi = NULL;"],
     "Sonuç: 0 satır", "kesildi IS NULL → 102, 104"),
]


def hata_blok(d, t, y, i, ilk=False):
    no, baslik, kod, yanlis, dogru = HATALAR[i]
    pill(d, (70, y), "HATA " + no, fill=RED, size=44)
    d.text((70, y + 82), baslik, font=font("ExtraBold", 50), fill=TEXT)
    y = code_box(d, (40, y + 165), kod, size=HC, w=1000, title="rapor.sql")
    y = sallanan_sonuc(d, t, y + 30, yanlis, t0=0.9 if ilk else 0.3, size=54)
    td = 2.2 if ilk else 1.4
    if R.visible(t, td):
        yy = y + 26 + R.rise(t, td, 30)
        d.rounded_rectangle([40, yy, 1040, yy + 140], radius=26, fill=CARD, outline=GREEN, width=3)
        d.text((80, yy + 22), "Doğrusu:", font=font("Bold", 36), fill=GREEN)
        d.text((80, yy + 70), dogru, font=mono(42, True), fill=GREEN)


def n_hook(d, t):
    y = hook_title(d, HOOK2, 200, 88)
    hata_blok(d, t, y + 30, 0, ilk=True)


def n_hata(i):
    def s(d, t):
        hata_blok(d, t, 330, i)
    return s


def n_kart(d, t):
    pill(d, (70, 230), "KAYDET · 4 kural", fill=YELLOW, size=56)
    kur = [("1", "NOT IN + NULL → NOT EXISTS"), ("2", "Sağ tablo filtresi ON'a yazılır."),
           ("3", "Saatli tarihte < ertesi gün."), ("4", "= NULL değil, IS NULL yaz.")]
    y = 360
    for k, (n, m) in enumerate(kur):
        if R.visible(t, 0.2 + 0.35 * k):
            yy = y + R.rise(t, 0.2 + 0.35 * k, 30)
            d.rounded_rectangle([40, yy, 1040, yy + 170], radius=26, fill=CARD, outline=TEAL, width=3)
            d.text((80, yy + 46), n, font=font("Black", 66), fill=YELLOW)
            d.text((160, yy + 56), m, font=font("Black", 50), fill=TEXT)
        y += 200
    if R.visible(t, 1.8):
        d.text((70, y + 10), "Hiçbiri hata vermez. Kontrol et.", font=font("ExtraBold", 48), fill=TEAL)
    if R.visible(t, 2.4):
        pill(d, (70, y + 100), "Her gün 1 hata → profil · TAKİP ET", fill=PINK, size=46)


if HANGI in ("hepsi", "lag"):
    print(reel("reel_30gun_sql_gun27_lag", zincir([(3.5, l_hook), (2.5, l_neden), (5.5, l_kart), (4.5, l_ab)]),
               D, seed=127))
if HANGI in ("hepsi", "derleme"):
    print(reel("reel_veri_silen_4hata_derleme", zincir([(4.6, n_hook), (3.8, n_hata(1)), (3.8, n_hata(2)),
                                                       (3.8, n_hata(3)), (5.6, n_kart)]), D, seed=1230))
