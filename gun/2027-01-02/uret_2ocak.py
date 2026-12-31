"""2 Ocak 2027 (Cumartesi) 18:00 30 SQL HATASI · 10/30 'Telefonu düzelttim, 6 müşteri aynı numara oldu'.
30 Aralık konu kararı: başlangıç seviyesi VERİ DEĞİŞTİREN komut (WHERE'siz UPDATE).
31 Aralık TEK DEĞİŞİKLİK: etiketleme çağrısı ve A/B sorusu YOK; son kart = KAYDET kartı (büyük KAYDET, tek satır kural, Yarın 11/30 + Takip et).
29 Aralık ilk kare kuralı (a): tam 2 satırlık komut (≤32 karakter), WHERE eksikliği sarı işaretli; büyük kırmızı sonuç.
Tempo 4,6 / 9,8 / 8,8 / 3,0 = 26,2 sn. musteri 6 satır; WHERE'siz UPDATE → 6 satır, 1 farklı telefon, 5 eski numara kayıp;
doğrusu önce SELECT ... WHERE id = 1 (1 satır: Ayşe), sonra UPDATE ... WHERE id = 1 → 1 satır.
Doğrulama: sql_dogrula.py (sql_dogrula_cikti.txt)."""
import sys, math
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from v5_ortak import *
from uretim import reel
import v5_ortak

D = "/home/claude/sqlogreniyorum-medya/gun/2027-01-02/"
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


def sigdir(d, s, w, size, weight="Black"):
    while d.textlength(s, font=font(weight, size)) > w and size > 40:
        size -= 2
    return size


HOOK = [("Telefonu düzelttim,", TEXT), ("6 müşteri aynı", TEXT), ("numara oldu.", PINK)]
print("fit_size:", v5_ortak._ns["fit_size"](HOOK, 92))
QH = ["UPDATE musteri", "SET telefon = '0532 999 99 99';"]
SERI = "30 SQL HATASI · 10/30"
CS = 50


def h_hook(d, t):
    pill(d, (70, 240), SERI, fill=YELLOW, size=44)
    y = hook_title(d, HOOK, 370, 92)
    top = y + 40
    yc = code_box(d, (40, top), QH, size=CS, w=1000, title="telefon.sql")
    fm = mono(CS)
    ly = top + 34 + 56 + int(CS * 1.5) + CS + 6
    x1 = 40 + 34 + d.textlength("SET telefon = '0532 999 99 99'", font=fm)
    x2 = 40 + 34 + d.textlength("SET telefon = '0532 999 99 99';", font=fm)
    assert x2 < 1030, ("kod taşıyor", x2)
    d.rectangle([x1 - 6, ly, x2 + 6, ly + 8], fill=YELLOW)
    d.text((x2 - 150, ly + 12), "WHERE yok", font=font("Black", 32), fill=YELLOW)
    y0 = yc + 54
    dx = int(8 * math.sin((t - 0.9) * 2 * math.pi / 0.1)) if 0.9 <= t <= 1.2 else 0
    s = "→ 6 satır değişti"
    fs = sigdir(d, s, 900, 104)
    d.rounded_rectangle([40 + dx, y0, 1040 + dx, y0 + 170], radius=26, fill=CARD, outline=RED, width=4)
    d.text((80 + dx, y0 + 22), s, font=font("Black", fs), fill=RED)
    if R.visible(t, 1.4):
        text_block(d, (70, y0 + 200 + R.rise(t, 1.4, 40)), "Neden?", font("Black", 96), fill=TEXT, max_w=940)
    assert y0 + 200 + 120 < 1560, ("hook taşıyor", y0)


ROWS = [("Ayşe", "0532 111 11 11", False), ("Mehmet", "0533 222 22 22", True), ("Can", "0535 333 33 33", True),
        ("Ece", "0536 444 44 44", True), ("Zeynep", "0537 555 55 55", True), ("Burak", "0538 666 66 66", True)]


def h_neden(d, t):
    pill(d, (70, 230), "NEDEN?", fill=RED, size=46)
    y = R.caption(d, t, "UPDATE'te WHERE yoksa [tablodaki her satır] değişir:", 330,
                  start=0.2, size=50, hl=PINK, weight="ExtraBold")
    yy = y + 30
    if R.visible(t, 1.6):
        d.text((70, yy), "müşteri", font=font("Bold", 36), fill=MUTED)
        d.text((330, yy), "eski no", font=font("Bold", 36), fill=MUTED)
        d.text((690, yy), "yeni no", font=font("Bold", 36), fill=MUTED)
        yy += 56
        fm = mono(32)
        for i, (ad, eski, kayip) in enumerate(ROWS):
            if not R.visible(t, 1.8 + i * 0.45):
                break
            cy = yy + i * 82
            col = RED if kayip else GREEN
            d.rounded_rectangle([40, cy, 1040, cy + 70], radius=16, fill=CARD2, outline=col, width=2)
            d.text((70, cy + 12), ad, font=font("Bold", 42), fill=TEXT)
            d.text((330, cy + 18), eski, font=fm, fill=MUTED)
            if kayip:
                w = d.textlength(eski, font=fm)
                d.line([330, cy + 36, 330 + w, cy + 36], fill=RED, width=4)
            d.text((690, cy + 18), "0532 999…", font=fm, fill=col)
        yy += 6 * 82
    if R.visible(t, 5.4):
        d.text((60, yy + 24), "5 müşterinin numarası gitti.", font=font("Black", 56), fill=RED)
        d.text((60, yy + 104), "Geri alma tuşu yok.", font=font("Black", 56), fill=TEXT)
        assert yy + 180 < 1560, ("neden taşıyor", yy)


Q1 = ["SELECT * FROM musteri", "WHERE id = 1;"]
Q2 = ["UPDATE musteri", "SET telefon = '0532 999 99 99'", "WHERE id = 1;"]


def h_dogru(d, t):
    pill(d, (70, 230), "DOĞRUSU", fill=GREEN, size=50)
    d.text((70, 330), "1) Önce aynı WHERE ile SELECT", font=font("Black", 48), fill=TEXT)
    y = code_box(d, (40, 400), Q1, size=46, w=1000, title="once_bak.sql")
    if R.visible(t, 1.0):
        yy = y + 18 + R.rise(t, 1.0, 30)
        d.text((70, yy), "→ 1 satır: Ayşe", font=font("Black", 60), fill=GREEN)
    y = y + 18 + 90
    if R.visible(t, 3.0):
        yy = y + R.rise(t, 3.0, 40)
        d.text((70, yy), "2) Sonra UPDATE, aynı WHERE", font=font("Black", 48), fill=TEXT)
        y2 = code_box(d, (40, yy + 70), Q2, size=46, w=1000, title="telefon.sql")
        if R.visible(t, 4.2):
            d.text((70, y2 + 18), "→ 1 satır değişti", font=font("Black", 60), fill=GREEN)
        assert y2 + 18 + 80 < 1560, ("doğrusu taşıyor", y2)


def yer_imi(d, x, y, w=70, h=96, col=YELLOW):
    d.polygon([(x, y), (x + w, y), (x + w, y + h), (x + w / 2, y + h - 26), (x, y + h)], fill=col)


def h_son(d, t):
    yy = 230
    d.rounded_rectangle([40, yy, 1040, yy + 560], radius=30, fill=CARD, outline=YELLOW, width=4)
    yer_imi(d, 90, yy + 46)
    d.text((190, yy + 30), "KAYDET", font=font("Black", 110), fill=YELLOW)
    for i, s in enumerate(["UPDATE / DELETE'ten önce", "aynı WHERE ile", "SELECT çalıştır."]):
        d.text((90, yy + 200 + i * 104), s, font=font("Black", 64), fill=TEXT if i < 2 else TEAL)
    y2 = yy + 600
    d.rounded_rectangle([40, y2, 1040, y2 + 360], radius=26, fill=CARD2, outline=PINK, width=3)
    d.text((80, y2 + 24), "Yarın 11/30:", font=font("ExtraBold", 50), fill=TEXT)
    d.text((80, y2 + 96), "Kalemi 40 TL'ye ekledim,", font=font("Black", 52), fill=PINK)
    d.text((80, y2 + 160), "kasada 12 TL çıktı", font=font("Black", 52), fill=PINK)
    d.rounded_rectangle([80, y2 + 250, 400, y2 + 330], radius=40, fill=PINK)
    d.text((112, y2 + 262), "+ Takip et", font=font("Black", 46), fill=BG)
    assert y2 + 360 < 1560, ("son kart taşıyor", y2)


print(reel("reel_30_sql_hatasi_10_telefon_ayni_numara",
           zincir([(4.6, h_hook), (9.8, h_neden), (8.8, h_dogru), (3.0, h_son)]), D, seed=270))
