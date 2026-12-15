import sys; sys.path.insert(0,'studio/engine')
from wbphoto import *
G='media/2026-12-15/gemini/'
o='/tmp/'
news_card(G+'medusa_map.jpg',o+'news.jpg','كابل Medusa يوصل للجزائر في منتصف 2027',tag='إنترنت',source='وزارة البريد والمواصلات')
carousel_cover(G+'medusa_seabed_cable.jpg',o+'c1.jpg','واش لازم تعرف على كابل Medusa',tag='إنترنت',sub='4 حوايج في دقيقة')
carousel_point(G+'medusa_fibre_section.jpg',o+'c2.jpg',2,'حتى 20 تيرابيت في الثانية','هذي السعة القصوى لكل زوج ألياف في الكابل، حسب بيان وزارة البريد والمواصلات يوم 13 ديسمبر.',2,5)
carousel_cta(G+'medusa_seabed_cable.jpg',o+'c5.jpg','تابع واش بايت لجديد التقنية في الجزائر','وشارك البوست مع صحابك')
from PIL import Image
ims=[Image.open(o+n).resize((360,450)) for n in ['news.jpg','c1.jpg','c2.jpg','c5.jpg']]
c=Image.new('RGB',(1440,450))
for i,x in enumerate(ims): c.paste(x,(i*360,0))
c.save(o+'sheet.jpg')
