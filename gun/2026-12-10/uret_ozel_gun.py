"""10 Aralık 10:15 özel gün story'si: Ada Lovelace'ın doğum günü (10 Aralık 1815). Sıcak, etiketletir."""
import sys
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from uretim import story_card
from brand import PINK
print(story_card("/home/claude/sqlogreniyorum-medya/gun/2026-12-10/story_1015_ozelgun_lovelace_v5.png",
    "10 ARALIK · ADA LOVELACE",
    "İlk programı [kâğıda] yazdı",
    ["10 Aralık 1815'te Londra'da doğdu.",
     "1843'te Babbage'ın Analitik Makinesi için Bernoulli sayılarını hesaplayan adımları yazdı.",
     "Bu notlar ilk bilgisayar programı sayılıyor.",
     "İlk kodunu kime gösterdin? Onu etiketle."],
    footer="Doğum günün kutlu olsun, Ada.", tag_col=PINK))
