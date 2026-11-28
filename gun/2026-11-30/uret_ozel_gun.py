"""30 Kasım 10:15 özel gün story'si: Dünya Bilgisayar Güvenliği Günü (1988'den beri). SQL açısı: girdiyi sorguya yapıştırma.
Doğrulama: sql_dogrula.py 'GUVENLIK' satırı (yapıştırma → 5 satırın hepsi, parametreli → 0 satır)."""
import sys
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from uretim import story_card
from brand import TEAL
print(story_card("/home/claude/sqlogreniyorum-medya/gun/2026-11-30/story_1015_bilgisayar_guvenligi_gunu_v5.png",
    "30 KASIM · BİLGİSAYAR GÜVENLİĞİ GÜNÜ",
    "Bugün kodunu da [koru]",
    ["Kullanıcının yazdığını sorguya yapıştırma: ' OR '1'='1 girilince tablonun tamamı döner.",
     "Parametre kullan: WHERE ad = ? → aynı girdi 0 satır getirir.",
     "Şifresi hâlâ 123456 olan arkadaşını etiketle."],
    footer="1988'den beri her yıl 30 Kasım'da kutlanıyor.", tag_col=TEAL))
