"""9 Aralık 10:15 özel gün story'si: Grace Hopper'ın doğumunun 120. yılı (9 Aralık 1906). Sıcak, etiketletir."""
import sys
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from uretim import story_card
from brand import PINK
print(story_card("/home/claude/sqlogreniyorum-medya/gun/2026-12-09/story_1015_ozelgun_hopper_v5.png",
    "9 ARALIK · GRACE HOPPER 120. YIL",
    "Kodu [İngilizce] yazdırma fikri",
    ["9 Aralık 1906'da doğdu; bilgisayar öncüsü, ABD Donanması'nda amiral.",
     "Kodun İngilizce kelimelerle yazılmasını savundu; FLOW-MATIC, COBOL'a ilham oldu.",
     "SQL'in okunur kelimeleri de bu fikrin devamı.",
     "Sana kod yazmayı sevdiren kişiyi etiketle."],
    footer="Doğum günün kutlu olsun, Grace Hopper.", tag_col=PINK))
