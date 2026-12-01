"""3 Aralık 10:15 özel gün story'si: Dünya Engelliler Günü (BM, 1992'den beri). Yazılım açısı: erişilebilirlik. Mizah yok."""
import sys
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from uretim import story_card
from brand import TEAL
print(story_card("/home/claude/sqlogreniyorum-medya/gun/2026-12-03/story_1015_dunya_engelliler_gunu_v5.png",
    "3 ARALIK · DÜNYA ENGELLİLER GÜNÜ",
    "İyi yazılım [herkes] için çalışır",
    ["Görsele alt metin ekle: ekran okuyucu onu sesli okur.",
     "Bilgiyi yalnız renkle verme: her göz kırmızıyı ve yeşili ayırmaz.",
     "Klavyeyle de kullanılabilsin: herkes fare kullanamaz.",
     "Erişilebilir uygulama yapan arkadaşını etiketle."],
    footer="BM 1992'den beri 3 Aralık'ı Dünya Engelliler Günü olarak anıyor.", tag_col=TEAL))
