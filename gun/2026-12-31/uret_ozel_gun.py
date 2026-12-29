"""31 Aralık 10:15 özel gün story'si: yılbaşı arifesi. SQL açısı, sıcak, etiketletir."""
import sys
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from uretim import story_card
from brand import PINK
print(story_card("/home/claude/sqlogreniyorum-medya/gun/2026-12-31/story_1015_ozelgun_yilbasi_v5.png",
    "31 ARALIK · YILBAŞI",
    "SELECT * FROM [2027];",
    ["2026'da yazdığın ilk sorguyu hatırlıyor musun?",
     "WHERE dilek = 'yeni iş' OR dilek = 'ilk maaş' … 2027'de sonuç boş dönmesin.",
     "2027'de SQL'e birlikte başlayacağın arkadaşını etiketle."],
    footer="Mutlu yıllar! Bu yıl bizimle sorgu yazan herkese teşekkürler.", tag_col=PINK))
