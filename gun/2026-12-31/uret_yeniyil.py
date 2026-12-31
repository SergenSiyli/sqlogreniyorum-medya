"""1 Ocak 00:00 yeni yıl story'si (Sergen istedi, 31 Aralık 22:00)."""
import sys
sys.path.insert(0, "/home/claude/sqlogreniyorum-medya/araclar")
from brand import *
W,H=1080,1920
img,d=canvas(W,H)
d.text((70,250),HANDLE,font=font("Bold",32),fill=MUTED)
pill(d,(70,310),"YENİ YIL",fill=YELLOW)
d.text((70,420),"Mutlu yıllar!",font=font("ExtraBold",104),fill=TEXT)
y=code_box(d,(60,600),["SELECT 'Mutlu yıllar!' AS mesaj","WHERE EXTRACT(YEAR FROM","      CURRENT_DATE) = 2027;"],size=36,w=960,title="yeni_yil.sql")
y+=50
d.text((70,y),"Bu gece 00:00'a kadar bu sorgu boş döner.",font=font("SemiBold",38),fill=MUTED)
d.text((70,y+52),"00:00'dan sonra:",font=font("SemiBold",38),fill=MUTED)
y=table(d,(60,y+130),["mesaj"],[["Mutlu yıllar!"]],[960],size=38,hl_rows=[0])
d.text((70,y+22),"(1 satır)",font=mono(28),fill=GREEN)
yy=y+120
text_block(d,(70,yy),"Bu yıl bizimle sorgu yazan herkese teşekkürler. 2027'de sorguların ilk denemede çalışsın, hedeflerin boş dönmesin.",font("SemiBold",40),fill=TEXT,max_w=940)
d.text((70,1760),"2027",font=font("ExtraBold",40),fill=YELLOW)
img.save("story_0000_yeniyil_v5.png")
print("ok")
