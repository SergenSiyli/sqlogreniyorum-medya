"""4 Aralık 10:15 özel gün story'si: Dünya Madenciler Günü. Saygı, mizah yok."""
import sys
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from uretim import story_card
from brand import TEAL
print(story_card("/home/claude/sqlogreniyorum-medya/gun/2026-12-04/story_1015_dunya_madenciler_gunu_v5.png",
    "4 ARALIK · DÜNYA MADENCİLER GÜNÜ",
    "Yerin altındaki [emeğe] saygıyla",
    ["Biz ekranda veri kazıyoruz; onlar yerin yüzlerce metre altında.",
     "Elektriğimizin ve bilgisayarlarımızın arkasında onların emeği var.",
     "Güvenli bir iş günü her madencinin hakkı.",
     "Madenci bir yakının varsa etiketle, teşekkürümüzü ilet."],
    footer="Tüm madencilerin Dünya Madenciler Günü kutlu olsun.", tag_col=TEAL))
