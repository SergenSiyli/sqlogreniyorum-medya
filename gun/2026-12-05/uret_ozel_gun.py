"""5 Aralık 10:15 özel gün story'si: Dünya Kadın Hakları Günü (Türkiye'de kadınlara seçme-seçilme hakkı, 5 Aralık 1934). Sıcak, saygılı, mizah yok."""
import sys
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from uretim import story_card
from brand import PINK
print(story_card("/home/claude/sqlogreniyorum-medya/gun/2026-12-05/story_1015_kadin_haklari_gunu_v5.png",
    "5 ARALIK · DÜNYA KADIN HAKLARI GÜNÜ",
    "Kodun ve verinin [kadınlarına]",
    ["5 Aralık 1934'te Türkiye'de kadınlar milletvekili seçme ve seçilme hakkını kazandı.",
     "Ada Lovelace'tan Grace Hopper'a, yazılım tarihini kadınlar da yazdı.",
     "Bugün de sorgu yazan, veri analiz eden her kadına teşekkürler.",
     "Kod yazan, veriyle çalışan bir kadın arkadaşını etiketle."],
    footer="Dünya Kadın Hakları Günü kutlu olsun.", tag_col=PINK))
