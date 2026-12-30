"""1 Ocak 10:15 özel gün story'si: yeni yıl. SQL açısı, sıcak, etiketletir."""
import sys
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from uretim import story_card
from brand import PINK
print(story_card("/home/claude/sqlogreniyorum-medya/gun/2027-01-01/story_1015_ozelgun_yeniyil_v5.png",
    "1 OCAK · YENİ YIL",
    "INSERT INTO [hedefler] VALUES ('SQL');",
    ["2027'nin ilk sorgusu senin hedefin olsun.",
     "Her gün 18:00'de 1 SQL hatası: 30 bölümde sağlam temel, kimse tek başına öğrenmesin.",
     "Bu yıl SQL öğrenmeye birlikte söz verdiğin arkadaşını etiketle."],
    footer="Mutlu yıllar! 2027'de sorguların hep doğru sonuç dönsün.", tag_col=PINK))
